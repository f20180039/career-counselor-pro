import os
from flask import Flask, request, jsonify, render_template_string
from agent_logic import career_bot

app = Flask(__name__)

# Simple HTML UI embedded for reliability
HTML_UI = """
<!DOCTYPE html>
<html>
<head><title>Career AI</title></head>
<body style="font-family:sans-serif; max-width:500px; margin:auto; padding:20px;">
    <h2>Career Counselor Agent</h2>
    <div id="chat" style="border:1px solid #ccc; height:300px; overflow-y:scroll; padding:10px; margin-bottom:10px;"></div>
    <input type="text" id="msg" style="width:70%"><button onclick="send()">Send</button>
    <script>
        async function send() {
            const m = document.getElementById('msg');
            const c = document.getElementById('chat');
            c.innerHTML += `<p><b>You:</b> ${m.value}</p>`;
            const r = await fetch('/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message: m.value})
            });
            const d = await r.json();
            c.innerHTML += `<p><b>AI:</b> ${d.response || d.error}</p>`;
            m.value = '';
        }
    </script>
</body>
</html>
"""

@app.route('/', methods=['GET'])
def home():
    return render_template_string(HTML_UI)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_input = data.get("message", "")
    if not user_input: return jsonify({"error": "No message"}), 400
    try:
        response = career_bot.chat(user_input)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
