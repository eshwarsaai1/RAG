import os
import json
import logging
from langchain_community.document_loaders import JSONLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.schema import Document

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# === Load JSON Knowledge ===
def load_json_knowledge(file_path, key_name):
    logging.info(f"🔍 Loading {key_name} knowledge from: {file_path}")
    if not os.path.exists(file_path):
        logging.warning(f"⚠️  File not found: {file_path}")
        return []

    with open(file_path, "r") as f:
        raw_data = json.load(f)

    docs = []
    logging.info(file_path)
    for item in raw_data:
        content = json.dumps(item, indent=2)  # Convert each JSON object into string format
        metadata = {"source": key_name, "title": item.get("widget") or item.get("object_name")}
        docs.append(Document(page_content=content, metadata=metadata))
    
    logging.info(f"✅ Loaded {len(docs)} {key_name} knowledge entries.")
    return docs

# === Split into Chunks ===
def chunk_documents(documents, chunk_size=500, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(documents)

# === Embedding Model ===
def load_embedding_model():
    logging.info("📦 Loading HuggingFace embedding model...")
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# === Save Vector DB ===
def save_to_vector_db(chunks, embeddings, persist_path="vectorstore"):
    logging.info(f"💾 Saving vector database to: {persist_path}")
    db = FAISS.from_documents(chunks, embeddings)
    db.save_local(persist_path)
    logging.info("🎉 Vector DB creation complete.")

# === Main Pipeline ===
def main():
    # File paths
    widgets_json_path = "database/widgets.json"
    objects_json_path = "database/wm-objects-knowledge.json"
    validation_path = "resources/validation.json"

    # Load knowledge sources
    widget_docs = load_json_knowledge(widgets_json_path, "Widgets")
    object_docs = load_json_knowledge(objects_json_path, "Objects")
    validation_docs = load_json_knowledge(validation_path, "Objects")

    # Combine all docs
    all_docs = object_docs + widget_docs + validation_docs
    if not all_docs:
        logging.error("❌ No knowledge documents found. Exiting...")
        return

    # Split into chunks
    chunks = chunk_documents(all_docs)

    # Load embeddings and save
    embeddings = load_embedding_model()
    save_to_vector_db(chunks, embeddings)

    logging.info("✅ Knowledge base successfully embedded and stored in FAISS.")

if __name__ == "__main__":
    main()
