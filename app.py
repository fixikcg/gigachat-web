"""Flask-приложение: веб-чат на базе GigaChat (Сбер).

Локальный запуск:
    pip install -r requirements.txt
    python app.py

Открыть: http://127.0.0.1:8000
"""
import os
from flask import Flask, request, jsonify, render_template
from openai import OpenAI

app = Flask(__name__)

# Ключ берём из переменной окружения (на хостинге) или из config.py (локально)
try:
    import config
    API_KEY = config.API_KEY
    BASE_URL = config.BASE_URL
    MODEL = config.MODEL
except Exception:
    API_KEY = os.environ.get("GIGA_API_KEY", "")
    BASE_URL = os.environ.get("GIGA_BASE_URL", "https://api.aistudio.giga.chat/v1")
    MODEL = os.environ.get("GIGA_MODEL", "GigaChat-4-37B-A4B")

MODEL = os.environ.get("GIGA_MODEL", MODEL or "GigaChat-4-37B-A4B")

SYSTEM_PROMPT = ("Ты — дружелюбный русскоязычный ассистент GigaChat от Сбера. "
                 "Отвечай подробно, понятным языком, по-русски.")


def get_client():
    return OpenAI(base_url=BASE_URL, api_key=API_KEY)


@app.route("/")
def index():
    return render_template("index.html", model=MODEL)


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    messages = data.get("messages", [])
    if not messages:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    # Гарантируем, что первым идёт system-промпт
    messages = [m for m in messages if m.get("role") != "system"]
    full = [{"role": "system", "content": SYSTEM_PROMPT}] + messages

    try:
        client = get_client()
        response = client.chat.completions.create(
            model=MODEL,
            messages=full,
            max_tokens=1500,
            temperature=0.7,
        )
        answer = response.choices[0].message.content
        return jsonify({"reply": answer})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)), debug=False)