# models/text_embedder.py
from sentence_transformers import SentenceTransformer
import torch

class TextEmbedder:
    def __init__(self):
        device = "cuda" if torch.cuda.is_available() else "cpu"

        # 🔍 用于检索（中文query更稳）
        self.search_model = SentenceTransformer(
            "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
            device=device
        )

        # 🗂 用于分类（CV/NLP/RL区分更强）
        self.classify_model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2",
            device=device
        )

    def embed_for_search(self, texts):
        if isinstance(texts, str):
            texts = [texts]
        return self.search_model.encode(texts, convert_to_numpy=True, show_progress_bar=False)

    def embed_for_classify(self, texts):
        if isinstance(texts, str):
            texts = [texts]
        return self.classify_model.encode(texts, convert_to_numpy=True, show_progress_bar=False)
