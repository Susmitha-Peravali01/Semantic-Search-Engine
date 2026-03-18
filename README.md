
# Semantic Search Engine (MongoDB Atlas + React + Python)

A full-stack semantic search engine that uses vector embeddings to find documents based on meaning rather than just keywords.

## 🚀 Setup Instructions

### 1. Prerequisites
- [Node.js](https://nodejs.org/) (v18+)
- [Python](https://www.python.org/) (v3.9+)
- [MongoDB Atlas Account](https://www.mongodb.com/cloud/atlas)

### 2. Database Configuration
1. Create a cluster on MongoDB Atlas.
2. Create a database `semantic_db` and collection `documents`.
3. **Crucial**: Create an Atlas Vector Search index named `vector_index` on the `documents` collection:
   ```json
   {
     "fields": [
       {
         "numDimensions": 384,
         "path": "embedding",
         "similarity": "cosine",
         "type": "vector"
       }
     ]
   }
   ```

### 3. Environment Setup
Replace `YOUR_MONGODB_ATLAS_CONNECTION_STRING` in these files with your Atlas URI:
- `backend/index.js`
- `python-scripts/generate_embeddings.py`

### 4. Installation & Running

#### Step A: Python Setup (Embeddings)
```bash
cd python-scripts
pip install -r requirements.txt
# Download the model and generate initial vectors
python download_model.py
python generate_embeddings.py
```

#### Step B: Backend (Node.js)
```bash
cd backend
npm install
node index.js
```

#### Step C: Frontend (React)
```bash
cd frontend
npm install
npm run dev
```

## 📂 Project Structure
- `/backend`: Express.js server handling MongoDB and calling Python scripts.
- `/frontend`: React.js UI built with Vite.
- `/python-scripts`: NLP logic using `sentence-transformers` to generate vector embeddings.
- `/python-scripts/model`: Local copy of the AI model for faster execution.

## 🛠 Tech Stack
- **Database**: MongoDB Atlas Vector Search
- **Frontend**: React.js, Vite, Axios
- **Backend**: Node.js, Express
- **AI/ML**: Python, Sentence-Transformers (all-MiniLM-L6-v2)
