import requests
import config
from query_rag import retrieve_relevant_json
import json

# Function to query Code Llama via Ollama // 7b-instruct / 7b-code
def query_codellama(prompt, model=config.OLLAMA_MODEL):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        }
    )
    if response.status_code == 200:
        output = response.json()["response"]
        return output
    else:
        print(f"❌ Ollama error: {response.text}")
        raise Exception("Ollama did not respond successfully.")
    


query = input("Enter your query: ")
retrieved_json = retrieve_relevant_json(query)
with open(config.WM_OBJECTS_JSON, "r", encoding="utf-8") as file:
    wm_objects_knowledge = file.read()
retrieved_json.append(wm_objects_knowledge)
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
{wm_objects_knowledge}

### Developer Query:
{query}

### JSON Output:
"""
print(prompt)
print(query_codellama(prompt))