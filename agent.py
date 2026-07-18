import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

conversations = {}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    session_id = data.get('session_id', 'default')
    user_message = data.get('message', '')
    
    if session_id not in conversations:
        conversations[session_id] = [
            {"role": "system", "content": "You are a helpful AI assistant. Be concise but thorough."}
        ]
    
    conversations[session_id].append({"role": "user", "content": user_message})
    
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=conversations[session_id],
            temperature=0.7,
            max_tokens=2000
        )
        
        ai_message = response.choices[0].message.content
        conversations[session_id].append({"role": "assistant", "content": ai_message})
        
        return jsonify({"response": ai_message, "status": "success"})
        
    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}", "status": "error"})

@app.route('/clear', methods=['POST'])
def clear():
    session_id = request.json.get('session_id', 'default')
    if session_id in conversations:
        conversations[session_id] = [conversations[session_id][0]]
    return jsonify({"status": "cleared"})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
