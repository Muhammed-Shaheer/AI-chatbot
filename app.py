"""
AI Chatbot Web Application
Full stack chatbot using Flask (backend) + Gemini API (AI) + HTML/CSS/JS (frontend)

Author: Muhammed Shaheer
"""

from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

# -------------------------------------------------------------------
# IMPORTANT: Set your Gemini API key as an environment variable
# Get a free key from: https://aistudio.google.com/app/apikey
#
# On Windows (cmd):      set GEMINI_API_KEY=your_key_here
# On Windows (PowerShell): $env:GEMINI_API_KEY="your_key_here"
# -------------------------------------------------------------------
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    f"gemini-2.5-flash-lite:generateContent?key={GEMINI_API_KEY}"
)

# Simple in-memory chat history (resets when server restarts)
chat_history = []


@app.route("/")
def home():
    """Render the chat interface."""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """
    Receives a user message from the frontend, sends it to the Gemini API,
    and returns the AI-generated response as JSON.
    """
    user_message = request.json.get("message", "").strip()

    if not user_message:
        return jsonify({"reply": "Please type something!"})

    if not GEMINI_API_KEY:
        return jsonify({
            "reply": "⚠️ No API key configured. Set the GEMINI_API_KEY "
                     "environment variable and restart the server."
        })

    try:
        payload = {
            "contents": [
                {"parts": [{"text": user_message}]}
            ]
        }

        response = requests.post(GEMINI_URL, json=payload, timeout=20)
        data = response.json()

        # Extract the reply text from Gemini's response structure
        reply = (
            data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "Sorry, I couldn't generate a response.")
        )

    except Exception as e:
        reply = f"Error contacting AI service: {str(e)}"

    chat_history.append({"user": user_message, "bot": reply})
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
