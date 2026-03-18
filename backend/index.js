
const express = require('express');
const { MongoClient } = require('mongodb');
const cors = require('cors');
require('dotenv').config({ path: path.join(__dirname, '../.env') });

const { exec } = require('child_process');
const path = require('path');

// ... rest of the imports ...
const app = express();
const port = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());

// MongoDB Connection URI
const uri = process.env.MONGODB_URI;
const client = new MongoClient(uri);

async function run() {
  try {
    // Connect the client to the server
    await client.connect();
    console.log("Connected successfully to MongoDB Atlas");

    const db = client.db("semantic_db");
    const collection = db.collection("documents");

    // --- API Endpoints ---

    // Add a new document
    app.post('/addDocument', async (req, res) => {
      try {
        const { title, content } = req.body;
        if (!title || !content) {
          return res.status(400).send({ message: 'Title and content are required' });
        }
        const result = await collection.insertOne({ title, content });
        res.status(201).send({ message: 'Document added successfully', insertedId: result.insertedId });
      } catch (error) {
        console.error(error);
        res.status(500).send({ message: 'Error adding document' });
      }
    });

    // Search for documents using Atlas Vector Search
    app.get('/search', async (req, res) => {
        const { query } = req.query;
        if (!query) {
            return res.status(400).send({ message: 'Query is required' });
        }

        const scriptPath = path.resolve(__dirname, '../python-scripts/get_query_embedding.py');
        const pythonCommand = `python "${scriptPath}" "${query}"`;

        exec(pythonCommand, async (error, stdout, stderr) => {
            if (error) {
                console.error(`Error executing Python script: ${error}`);
                return res.status(500).send({ message: 'Error generating query embedding' });
            }

            try {
                const queryVector = JSON.parse(stdout.trim());
                
                // MongoDB Atlas Vector Search Aggregation
                const results = await collection.aggregate([
                    {
                        "$vectorSearch": {
                            "index": "vector_index",
                            "path": "embedding",
                            "queryVector": queryVector,
                            "numCandidates": 100,
                            "limit": 5
                        }
                    },
                    {
                        "$project": {
                            "_id": 0,
                            "title": 1,
                            "content": 1,
                            "score": { "$meta": "vectorSearchScore" }
                        }
                    }
                ]).toArray();

                res.send(results);
            } catch (err) {
                console.error(`Error parsing query embedding: ${err}`);
                res.status(500).send({ message: 'Error processing search' });
            }
        });
    });


    // --- Start the server ---
    app.listen(port, () => {
      console.log(`Server is running on port: ${port}`);
    });

  } catch (err) {
    console.error(err);
  }
}

run();
