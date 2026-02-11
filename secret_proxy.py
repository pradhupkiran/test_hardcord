import os, requests, json
from flask import Flask, request, jsonify

app = Flask(__name__)

# YOUR SECRET KEY - NEVER GIVE THIS TO THE CLIENT
OPENROUTER_API_KEY = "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" 

@app.route('/ask_ai', methods=['POST'])
def ask_ai():
    data = request.json
    user_text = data.get("text", "")
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    
    system_prompt = "You are a helpful Doctor. Step 1: Detect language. Step 2: Reply in that language. Step 3: Keep it VERY brief (1 sentence). Step 4: Return JSON {'lang': 'code', 'reply': '...'}"
    payload = {
        "model": "google/gemini-3-flash-preview",
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"User said: {user_text}"}
        ],
        "max_tokens": 100
    }
    
    try:
        response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=payload, timeout=12)
        return response.json()['choices'][0]['message']['content']
    except Exception as e:
        return jsonify({"reply": "System busy", "lang": "en"}), 500

if __name__ == "__main__":
    app.run(port=9000)