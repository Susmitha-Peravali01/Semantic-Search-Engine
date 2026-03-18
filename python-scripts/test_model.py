
from sentence_transformers import SentenceTransformer
import os

MODEL_NAME = 'paraphrase-MiniLM-L3-v2'

try:
    print(f"Loading model {MODEL_NAME}...")
    model = SentenceTransformer(MODEL_NAME)
    print("Model loaded successfully!")
    text = "This is a test sentence."
    embedding = model.encode(text)
    print(f"Embedding generated: {len(embedding)} dimensions")
except Exception as e:
    print(f"Error: {e}")
