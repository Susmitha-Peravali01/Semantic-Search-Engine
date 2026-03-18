
from huggingface_hub import snapshot_download
import os

MODEL_NAME = 'sentence-transformers/all-MiniLM-L6-v2'
local_dir = './model'

try:
    print(f"Downloading {MODEL_NAME} to {local_dir}...")
    snapshot_download(repo_id=MODEL_NAME, local_dir=local_dir, local_dir_use_symlinks=False)
    print("Download complete!")
except Exception as e:
    print(f"Error: {e}")
