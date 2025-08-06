import jsonlines
import faiss
import numpy as np
import ollama
import json
import logging
import config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Load the knowledge base
knowledge_base = []
with jsonlines.open(config.WIDGETS_JSONL) as reader:
    for obj in reader:
        knowledge_base.append(obj)
logging.info("knowledge is read successfully from jsonl")

# Function to generate embeddings using Ollama
def get_embedding(text):
    response = ollama.embeddings(model=config.OLLAMA_MODEL, prompt=text)
    return np.array(response["embedding"], dtype="float32")

# Generate embeddings for each JSON entry
vectors = np.array([get_embedding(json.dumps(entry)) for entry in knowledge_base])
logging.info("knowledge is embedded successfully")

# Store embeddings in FAISS
dimension = vectors.shape[1]  # Get embedding dimension
index = faiss.IndexFlatL2(dimension)  # L2 (Euclidean) similarity index
index.add(vectors)  # Add vectors to FAISS
logging.info("storing embeddings into index is done.")
# Save the FAISS index to disk
faiss.write_index(index, config.FAISS_INDEX_FILE)
logging.info("saved the index file of FAISS")