# models/image_embedder.py
from sentence_transformers import SentenceTransformer
from PIL import Image
import torch

class ImageTextEmbedder:
    def __init__(self, model_name="sentence-transformers/clip-ViT-B-32"):
        device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = SentenceTransformer(model_name, device=device)

    def embed_text(self, texts):
        if isinstance(texts, str):
            texts = [texts]
        return self.model.encode(texts, convert_to_numpy=True, show_progress_bar=False)

    def embed_image(self, image_path):
        img = Image.open(image_path).convert("RGB")
        return self.model.encode([img], convert_to_numpy=True, show_progress_bar=False)
