import faiss
import numpy as np
import ollama
import json
import jsonlines
import config

# Load the knowledge base
knowledge_base = []
with jsonlines.open(config.WIDGETS_JSONL) as reader:
    for obj in reader:
        knowledge_base.append(obj)

# Load the FAISS index
index = faiss.read_index(config.FAISS_INDEX_FILE)

# Function to generate embeddings using Ollama
def get_embedding(text):
    response = ollama.embeddings(model=config.OLLAMA_MODEL, prompt=text)
    return np.array(response["embedding"], dtype="float32")

# Function to retrieve relevant JSON objects
def retrieve_relevant_json(query, top_k=2):
    query_vector = np.array([get_embedding(query)]).astype("float32")
    distances, indices = index.search(query_vector, top_k)  # Retrieve top-k matches

    results = [knowledge_base[i] for i in indices[0]]
    return results

# Example query
if __name__ == "__main__":
    query = input("Enter your query: ")
    retrieved_json = retrieve_relevant_json(query,1)
    print(json.dumps(retrieved_json, indent=2))