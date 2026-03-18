
from transformers import AutoTokenizer, AutoModel
import torch

MODEL_NAME = 'sentence-transformers/all-MiniLM-L6-v2'

try:
    print(f"Loading tokenizer and model {MODEL_NAME}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModel.from_pretrained(MODEL_NAME)
    print("Tokenizer and Model loaded successfully!")
    
    text = "This is a test sentence."
    inputs = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)
    
    # Get the embedding (mean pooling of last hidden states)
    embeddings = outputs.last_hidden_state.mean(dim=1)
    print(f"Embedding generated: {embeddings.shape}")
except Exception as e:
    print(f"Error: {e}")
