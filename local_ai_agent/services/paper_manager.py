# services/paper_manager.py
import os, shutil
from pypdf import PdfReader
# from . import utils  # 如果你想放一些工具函数，可以有一个 utils；不用的话就删掉这一行

from models.text_embedder import TextEmbedder
from db.vector_store import VectorStore
from config import BASE_PAPER_DIR, TOPIC_DESCRIPTIONS

import numpy as np

class PaperManager:
    def __init__(self):
        self.embedder = TextEmbedder()
        self.store = VectorStore()
        # 提前把每个主题描述 embed 一次
        self.topic_names = list(TOPIC_DESCRIPTIONS.keys())
        # self.topic_embeddings = self.embedder.embed(
        #     [TOPIC_DESCRIPTIONS[t] for t in self.topic_names]
        # )
        self.topic_embeddings = self.embedder.embed_for_classify(
            [TOPIC_DESCRIPTIONS[t] for t in self.topic_names]
        )


    # def _extract_text_from_pdf(self, pdf_path, max_pages=5):
    #     reader = PdfReader(pdf_path)
    #     texts = []
    #     for i, page in enumerate(reader.pages[:max_pages]):
    #         texts.append(page.extract_text() or "")
    #     return "\n".join(texts)
    def _extract_text_from_pdf(self, pdf_path, max_pages=1):
        reader = PdfReader(pdf_path)
        texts = []
        for page in reader.pages[:max_pages]:
            texts.append(page.extract_text() or "")
        text = "\n".join(texts)

        # 去掉参考文献后面的内容（很重要：References 会带来大量噪声）
        lower = text.lower()
        for key in ["references", "bibliography"]:
            idx = lower.find(key)
            if idx != -1:
                text = text[:idx]
                break

        # 简单清理空白
        text = " ".join(text.split())
        return text


    def classify_topic(self, pdf_text):
        # doc_emb = self.embedder.embed(pdf_text)[0]
        doc_emb = self.embedder.embed_for_classify(pdf_text)[0]

        # 计算与各主题的余弦相似度
        sims = (self.topic_embeddings @ doc_emb) / (
            np.linalg.norm(self.topic_embeddings, axis=1) * np.linalg.norm(doc_emb) + 1e-8
        )
        best_idx = int(np.argmax(sims))
        return self.topic_names[best_idx], doc_emb

    def add_paper(self, pdf_path):
        # 1. 抽取文本
        text = self._extract_text_from_pdf(pdf_path)
        # 2. 分类
        topic, doc_emb = self.classify_topic(text)
        # 3. 移动文件到对应目录
        topic_dir = os.path.join(BASE_PAPER_DIR, topic)
        os.makedirs(topic_dir, exist_ok=True)
        filename = os.path.basename(pdf_path)
        new_path = os.path.join(topic_dir, filename)
        shutil.copy2(pdf_path, new_path)  # 或者 move：shutil.move

        # 4. 向量库里记录
        doc_id = new_path  # 简单起见，id 就用完整路径
        metadata = {
            "path": new_path,
            "topic": topic,
            "filename": filename,
        }
        self.store.add_paper(doc_id, doc_emb, metadata)
        return new_path, topic

    # def search_paper(self, query, top_k=5):
    #     # q_emb = self.embedder.embed(query)[0]
    #     q_emb = self.embedder.embed_for_search(query)[0]

    #     result = self.store.search_papers(q_emb, top_k=top_k)
    #     # result["metadatas"][0] 是一个列表
    #     hits = []
    #     for meta, dist in zip(result["metadatas"][0], result["distances"][0]):
    #         hits.append((meta["path"], meta.get("topic", ""), dist))
    #     return hits
    def search_paper(self, query, top_k=5, max_distance=0.35):
        q_emb = self.embedder.embed_for_search(query)[0]
        result = self.store.search_papers(q_emb, top_k=top_k)

        hits = []
        for meta, dist in zip(result["metadatas"][0], result["distances"][0]):
            # # cosine distance 越小越相关；超过阈值就过滤
            # if dist <= max_distance:
            #     hits.append((meta["path"], meta.get("topic", ""), float(dist)))
            hits.append((meta["path"], meta.get("topic", ""), float(dist)))
        return hits


    def organize_papers(self, folder_path):
            """批量扫描文件夹中的 PDF 并自动分类"""
            results = []
            for root, _, files in os.walk(folder_path):
                for f in files:
                    if f.lower().endswith(".pdf"):
                        pdf_path = os.path.join(root, f)
                        try:
                            new_path, topic = self.add_paper(pdf_path)
                            results.append((pdf_path, new_path, topic))
                        except Exception as e:
                            print(f"[SKIP] Failed to process {pdf_path}: {e}")
            return results