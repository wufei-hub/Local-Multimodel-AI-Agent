# services/image_manager.py
import os
from glob import glob
from models.image_embedder import ImageTextEmbedder
from db.vector_store import VectorStore

class ImageManager:
    def __init__(self, image_base_dir="./images"):
        self.image_base_dir = image_base_dir
        self.embedder = ImageTextEmbedder()
        self.store = VectorStore()

    def build_index(self):
        # 扫描所有图片
        exts = ["*.jpg", "*.jpeg", "*.png"]
        files = []
        for e in exts:
            files.extend(glob(os.path.join(self.image_base_dir, "**", e), recursive=True))

        for img_path in files:
            emb = self.embedder.embed_image(img_path)[0]
            meta = {"path": img_path}
            self.store.add_image(img_path, emb, meta)

    def search_image(self, query, top_k=5):
        q_emb = self.embedder.embed_text(query)[0]
        result = self.store.search_images(q_emb, top_k=top_k)
        hits = []
        for meta, dist in zip(result["metadatas"][0], result["distances"][0]):
            hits.append((meta["path"], dist))
        return hits
