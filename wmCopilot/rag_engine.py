import logging
import requests
import time
import json
from langchain_community.vectorstores import FAISS
from langchain_huggingface.embeddings import HuggingFaceEmbeddings

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Load vector DB using offline embedding model
logging.info("📦 Loading FAISS vector DB with HuggingFaceEmbeddings...")
embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db = FAISS.load_local("vectorstore", embedding_model, allow_dangerous_deserialization=True)
logging.info("✅ Vector DB loaded.")

# Function to query Code Llama via Ollama // 7b-instruct / 7b-code
def query_codellama(prompt, model="codellama:7b-instruct"):
    logging.info("🚀 Sending prompt to Code Llama via Ollama...")
    logging.info(f"📝 Prompt:\n{prompt}")
    start_time = time.time()

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        }
    )

    duration = time.time() - start_time
    logging.info(f"⏱️ Time taken for Code Llama response: {duration:.2f} seconds")

    if response.status_code == 200:
        raw_output = response.json()["response"]
        logging.info("📄 Raw LLM Output:")
        logging.info("-----------Start----------------")
        logging.info(raw_output)
        logging.info("----------End-------------------")
        return raw_output
    else:
        logging.error(f"❌ Ollama error: {response.text}")
        raise Exception("Ollama did not respond successfully.")

# Function to process query with context and LLM
def ask_question(query):
    logging.info(f"❓ Received question: {query}")
    start_total = time.time()

    # Step 1: Get relevant documents
    start_search = time.time()
    docs = db.similarity_search(query, k=3)
    search_duration = time.time() - start_search
    logging.info(f"🔍 Vector DB search time: {search_duration:.2f} seconds")

    # Step 2: Construct context
    context = "\n\n".join([doc.page_content for doc in docs])
    logging.info("----------  Context Stat ---------------------")
    logging.info(context)
    logging.info("---------- Context End ------------------------")

    # Step 3: Create prompt
    prompt = f"""
You are an expert WaveMaker application developer with deep knowledge of its widget APIs, variable management system, and JavaScript integration points.

Your task is to read the provided knowledge and user question, then return a valid JSON object with two fields:
- "details": A clear, concise summary of what the JavaScript code does in relation to the WaveMaker context (max 2–3 sentences).
- "code": A JavaScript snippet written for WaveMaker's syntax along with the user requesed logic. It should use one or more of WaveMaker-specific objects like `Page`, `Widgets`, `Variables`, `App`, or `ServiceVariable` as appropriate.
The code should follow WaveMaker best practices, be syntactically correct, and ready to be executed inside the `Script` tab or widget event handlers.

### Instructions:
- Output **only** a well-formed JSON object with the structure: {{ "details": "...", "code": "..." }}
- Do **not** include any markdown, extra comments, or explanations outside the JSON.
- Use double quotes for all string values inside the JSON.
- Escape any double quotes in the code using `\\` if needed.

---

### WaveMaker Widget/Variable Knowledge Context:
{context}

### Developer Query:
{query}

### JSON Output:
"""

    # Step 4: Call the LLM
    answer = query_codellama(prompt)

    # Step 5: Parse output to a dictionary
    if hasattr(answer, '__iter__') and not isinstance(answer, str):
        answer = ''.join(answer)

    try:
        response_json = json.loads(answer)
    except json.JSONDecodeError as e:
        logging.error(f"🛑 Failed to parse LLM response as JSON:\n{answer}")
        raise e

    total_duration = time.time() - start_total
    logging.info(f"✅ Total time for processing query: {total_duration:.2f} seconds")

    return response_json
