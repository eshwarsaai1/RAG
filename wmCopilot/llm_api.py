from flask import Flask, request, jsonify, make_response
from flask_cors import CORS
import logging
import json
from rag_engine import ask_question  # Uses XML guardrail config

app = Flask(__name__)

# Allow CORS for specific frontend origins
CORS(app, resources={r"/ask": {"origins": ["http://localhost:5173"]}}, supports_credentials=True)

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

@app.route('/ask', methods=['OPTIONS'])
def handle_options():
    """Handles preflight CORS request"""
    response = make_response()
    response.headers["Access-Control-Allow-Origin"] = "http://localhost:5173"
    response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Credentials"] = "true"
    response.status_code = 204  # No content
    return response

@app.route('/ask', methods=['POST'])
def ask():
    """Handles POST request"""
    try:
        query = request.json.get("query")
        if not query:
            return jsonify({"error": "Missing 'query' in request"}), 400

        logging.info(f"📥 Received query: {query}")
        response_data = ask_question(query)

        # Check if it's a JSON string
        if isinstance(response_data, str):
            try:
                response_data = json.loads(response_data)
            except json.JSONDecodeError as e:
                logging.error(f"❌ Failed to decode JSON: {e}")
                return jsonify({"error": "Invalid JSON from LLM"}), 500

        # Add CORS headers to response
        response = jsonify(response_data)
        response.headers["Access-Control-Allow-Origin"] = "http://localhost:5173"
        response.headers["Access-Control-Allow-Credentials"] = "true"
        return response

    except Exception as e:
        logging.error(f"❌ Exception during query handling.\n{e}", exc_info=True)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)
