
import os
from pymongo import MongoClient
from sentence_transformers import SentenceTransformer

# --- Configuration ---
MONGODB_URI = "mongodb+srv://myAtlasDBUser:mongodb_123@myatlasclusteredu.uqypwtg.mongodb.net/?appName=myAtlasClusterEDU"
DB_NAME = "semantic_db"
COLLECTION_NAME = "documents"
MODEL_NAME = 'all-MiniLM-L6-v2'  # A good starting model

# --- Main Script ---
def generate_embeddings():
    """
    Connects to MongoDB, generates embeddings for documents in a collection,
    and updates the documents with the embeddings.
    """
    # 1. Connect to MongoDB
    try:
        client = MongoClient(MONGODB_URI)
        db = client[DB_NAME]
        collection = db[COLLECTION_NAME]
        print("Connected successfully to MongoDB")
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        return

    # 2. Load the Sentence Transformer model
    try:
        model_path = os.path.join(os.path.dirname(__file__), 'model')
        model = SentenceTransformer(model_path)
        print(f"Sentence Transformer model '{MODEL_NAME}' loaded successfully.")
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    # 3. Fetch documents that don't have embeddings yet
    documents_to_process = collection.find({"embedding": {"$exists": False}})

    # 4. Generate and store embeddings
    for doc in documents_to_process:
        try:
            # Combine title and content for a richer embedding
            text_to_embed = f"{doc['title']}. {doc['content']}"

            # Generate the embedding
            embedding = model.encode(text_to_embed).tolist()

            # Update the document with the new embedding
            collection.update_one(
                {'_id': doc['_id']},
                {"$set": {"embedding": embedding}}
            )
            print(f"Generated and stored embedding for document: {doc['_id']}")

        except Exception as e:
            print(f"Error processing document {doc['_id']}: {e}")

    print("\nEmbedding generation complete.")

if __name__ == "__main__":
    # Example of how to add a document before generating embeddings
    # (You would typically do this through your backend API)
    client = MongoClient(MONGODB_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    # Clear the collection for a fresh start (optional)
    # collection.delete_many({})

    # Sample documents
    sample_docs = [
        {
            "title": "The Future of Artificial Intelligence",
            "content": "Artificial Intelligence is rapidly evolving, with new breakthroughs in machine learning and deep learning. This article explores the potential impacts on society."
        },
        {
            "title": "A Guide to Healthy Eating",
            "content": "Learn about the benefits of a balanced diet, including fruits, vegetables, and whole grains. We provide tips for meal planning and making nutritious choices."
        },
        {
            "title": 'The History of Space Exploration',
            'content': 'From the first rockets to the latest missions to Mars, this document covers the major milestones in humanity\'s quest to explore the cosmos.'
        }
    ]

    # Insert sample documents if the collection is empty
    if collection.count_documents({}) == 0:
        collection.insert_many(sample_docs)
        print("Inserted sample documents.")

    generate_embeddings()
