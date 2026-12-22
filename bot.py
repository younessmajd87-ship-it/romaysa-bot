import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

def send_message(chat_id, text, keyboard=None):
    data = {"chat_id": chat_id, "text": text}
    if keyboard:
        data["reply_markup"] = {
            "keyboard": keyboard,
            "resize_keyboard": True
        }
    requests.post(f"{API}/sendMessage", json=data, timeout=15)

@app.route("/")
def home():
    return "Romaysa Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    update = request.json or {}

    if "message" in update:
        msg = update["message"]
        chat_id = msg["chat"]["id"]
        user = msg.get("from", {})
        name = user.get("first_name", "User")
        text = msg.get("text", "")

        if text == "/start":
            send_message(
                chat_id,
                f"مرحبا {name} في Romaysa Bot ❤️",
                [["👤 حسابي", "ℹ️ معلومات الخدمات"],
                 ["💬 المساعدة", "📞 التواصل"]]
            )
        elif text == "👤 حسابي":
            send_message(chat_id,
                f"اسمك: {name}\nTelegram ID: {user.get('id')}")
        elif text == "ℹ️ معلومات الخدمات":
            send_message(chat_id, "معلومات الخدمات وشروطها هنا.")
        elif text == "💬 المساعدة":
            send_message(chat_id, "اكتب سؤالك هنا.")
        elif text == "📞 التواصل":
            send_message(chat_id, "تواصل مع الإدارة.")
        else:
            send_message(chat_id, "شكراً على رسالتك ❤️")

    return "OK"

url = os.environ.get("RENDER_EXTERNAL_URL")
if url:
    requests.post(
        f"{API}/setWebhook",
        json={"url": url + "/webhook"},
        timeout=15
    )
