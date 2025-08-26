from flask import Flask, request, jsonify
import openai
import os

app = Flask(__name__)

# Ключ OpenAI берём из переменной окружения (так безопаснее)
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",  # можно заменить на gpt-4.1 или gpt-5, если доступен
            messages=[
                {"role": "system", "content": "Ты умный ассистент, отвечай кратко и по делу."},
                {"role": "user", "content": user_message}
            ]
        )

        answer = response["choices"][0]["message"]["content"]
        return jsonify({"reply": answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
