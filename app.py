from flask import Flask, render_template, request, jsonify, session
from generator import ContentGenerator
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "contentcraft-secret-key-2024"

generator = ContentGenerator()

@app.route("/")
def index():
    content_types = generator.get_content_types()
    tones = generator.get_tones()
    return render_template("index.html", content_types=content_types, tones=tones)

@app.route("/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json()

        topic = data.get("topic", "").strip()
        content_type = data.get("content_type", "")
        tone = data.get("tone", "Professional")
        keywords = data.get("keywords", "")
        extra_instructions = data.get("extra_instructions", "")

        if not topic or len(topic) < 3:
            return jsonify({"success": False, "error": "Topic is required (minimum 3 characters)"}), 400

        if not content_type:
            return jsonify({"success": False, "error": "Please select a content type"}), 400

        result = generator.generate(content_type, topic, tone, keywords, extra_instructions)

        if result["success"]:
            session["last_content"] = result["content"]
            session["last_topic"] = topic
            session["last_content_type"] = content_type
            session["last_tone"] = tone

        return jsonify(result)

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/refine", methods=["POST"])
def refine():
    try:
        data = request.get_json()

        original_content = data.get("original_content", "").strip()
        refinement_instruction = data.get("refinement_instruction", "").strip()

        if not original_content:
            return jsonify({"success": False, "error": "No content to refine"}), 400

        if not refinement_instruction:
            return jsonify({"success": False, "error": "Please provide refinement instructions"}), 400

        result = generator.refine(original_content, refinement_instruction)
        return jsonify(result)

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/generate", methods=["POST"])
def api_generate():
    try:
        api_key = request.headers.get("X-API-Key")
        if api_key != "demo-key-123":
            return jsonify({"success": False, "error": "Invalid API Key"}), 401

        data = request.get_json()
        topic = data.get("topic", "").strip()
        content_type = data.get("content_type", "")
        tone = data.get("tone", "Professional")
        keywords = data.get("keywords", "")
        extra_instructions = data.get("extra_instructions", "")

        if not topic or len(topic) < 3:
            return jsonify({"success": False, "error": "Topic is required"}), 400

        result = generator.generate(content_type, topic, tone, keywords, extra_instructions)
        return jsonify(result)

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)