import os
import requests
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")

app = Flask(__name__, static_folder="static", static_url_path="/")
CORS(app)

MODELS = {
    "id-en": "Helsinki-NLP/opus-mt-id-en",
    "en-id": "Helsinki-NLP/opus-mt-en-id"
}

@app.get("/")
def root():
    # serve frontend
    return send_from_directory(app.static_folder, "index.html")

@app.post("/translate")
def translate():
    if not HF_API_KEY:
        return jsonify({ "error": "Server missing HF_API_KEY" }), 500

    payload = request.get_json(silent=True) or {}
    text = (payload.get("text") or "").strip()
    direction = payload.get("direction") or "id-en"

    if not text:
        return jsonify({ "error": "Text is required" }), 400
    if direction not in MODELS:
        return jsonify({ "error": "Invalid direction" }), 400

    model = MODELS[direction]
    url = f"https://api-inference.huggingface.co/models/{model}"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    try:
        hf_res = requests.post(url, headers=headers, json={"inputs": text}, timeout=60)
    except requests.RequestException as e:
        return jsonify({ "error": f"Upstream error: {str(e)}" }), 502

    # forward status codes but normalize payload
    try:
        data = hf_res.json()
    except ValueError:
        return jsonify({ "error": "Invalid response from provider" }), 502

    if hf_res.status_code != 200:
        # common messages
        return jsonify({ "error": data.get("error", "Upstream failure"), "status": hf_res.status_code }), 502

    # expected: list with {translation_text: ...}
    translation = None
    if isinstance(data, list) and data and isinstance(data[0], dict):
        translation = data[0].get("translation_text")

    if not translation:
        return jsonify({ "error": "Translation not found in response", "raw": data }), 502

    return jsonify({ "translation": translation, "model": model })

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
