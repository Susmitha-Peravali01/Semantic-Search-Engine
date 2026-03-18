
import sys
import json
import os
from sentence_transformers import SentenceTransformer

def get_embedding(query):
    # Absolute path to the model folder in the same directory as this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(script_dir, 'model')
    
    try:
        model = SentenceTransformer(model_path)
        embedding = model.encode(query).tolist()
        print(json.dumps(embedding))
    except Exception as e:
        # Print error to stderr so it doesn't pollute stdout for JSON.parse
        print(f"Error loading model: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        get_embedding(sys.argv[1])
    else:
        print("Usage: python get_query_embedding.py <query>", file=sys.stderr)
        sys.exit(1)
