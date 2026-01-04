# db/vector_store.py
import chromadb
from chromadb.config import Settings

class VectorStore:
    def __init__(self, persist_dir="./chroma_db"):
# ✅ 新版写法：本地持久化
        self.client = chromadb.PersistentClient(path=persist_dir)

        # self.paper_collection = self.client.get_or_create_collection(name="papers")
        # self.image_collection = self.client.get_or_create_collection(name="images")
        self.paper_collection = self.client.get_or_create_collection(
            name="papers",
            metadata={"hnsw:space": "cosine"}
        )
        self.image_collection = self.client.get_or_create_collection(
            name="images",
            metadata={"hnsw:space": "cosine"}
        )

    # ---- 文献相关 ----
    def add_paper(self, doc_id, embedding, metadata):
        self.paper_collection.add(
            ids=[doc_id],
            embeddings=[embedding],
            metadatas=[metadata],
        )

    def search_papers(self, query_embedding, top_k=5):
        result = self.paper_collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
        )
        return result

    # ---- 图像相关 ----
    def add_image(self, img_id, embedding, metadata):
        self.image_collection.add(
            ids=[img_id],
            embeddings=[embedding],
            metadatas=[metadata],
        )

    def search_images(self, query_embedding, top_k=5):
        result = self.image_collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
        )
        return result

    def persist(self):
        # duckdb+parquet 会自动持久化，这里可以留空或做一些清理逻辑
        pass
