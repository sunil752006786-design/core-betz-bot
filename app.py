import os
import logging
import requests
from flask import Flask, request, jsonify, send_from_directory

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
JOIN_CHANNEL_URL = os.environ.get(
    "JOIN_CHANNEL_URL", "https://t.me/+8_Spi9qPZtZlNjU9"
).strip()
VIP_GROUP_URL = os.environ.get(
    "VIP_GROUP_URL", "https://t.me/+8_Spi9qPZtZlNjU9"
).strip()
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "").strip()

WELCOME_TEXT = """🔥 1Win Club – Smart & Fast Updates 🚀

Welcome to core-betz Official Channel ✅
Yahan aapko milenge:

✅ Instant updates & alerts
✅ Fast and reliable services
✅ Easy-to-use features
✅ Regular new updates

🎯 Simple • Secure • Trusted

🎮 Top Games:
✈️ Aviator – Fly High, Cash Big!
🐔 Chicken Road – Hop, Dodge, Win!
🏆 core-betz – Play • Win • Cash Out!

👉 Abhi join karo aur gaming ka maza lo!"""

def telegram_api(method, payload):
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is not configured")
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/{method}"
    response = requests.post(url, json=payload, timeout=25)
    response.raise_for_status()
    result = response.json()
    if not result.get("ok"):
        raise RuntimeError(f"Telegram API error: {result}")
    return result

def public_base_url():
    # Render sets RENDER_EXTERNAL_URL automatically for deployed web services.
    return os.environ.get("RENDER_EXTERNAL_URL", "").rstrip("/")

def send_start_message(chat_id):
    base_url = public_base_url()
    banner_url = f"{base_url}/banner.jpg" if base_url else ""

    keyboard = {
        "inline_keyboard": [
            [{"text": "🚀 Join official channel", "url": JOIN_CHANNEL_URL}],
            [{"text": "⚡ Free VIP channel", "url": VIP_GROUP_URL}],
        ]
    }

    if banner_url:
        telegram_api("sendPhoto", {
            "chat_id": chat_id,
            "photo": banner_url,
            "caption": WELCOME_TEXT,
            "reply_markup": keyboard,
        })
    else:
        # Useful when running locally before deployment.
        telegram_api("sendMessage", {
            "chat_id": chat_id,
            "text": WELCOME_TEXT,
            "reply_markup": keyboard,
            "disable_web_page_preview": True,
        })

@app.get("/")
def home():
    return "Core-betz Telegram bot webhook is running.", 200

@app.get("/health")
def health():
    return jsonify({"ok": True}), 200

@app.get("/banner.jpg")
def banner():
    return send_from_directory("public", "banner.jpg", mimetype="image/jpeg")

@app.post("/webhook")
def webhook():
    if WEBHOOK_SECRET:
        supplied = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
        if supplied != WEBHOOK_SECRET:
            return jsonify({"ok": False, "error": "unauthorized"}), 403

    update = request.get_json(silent=True) or {}
    message = update.get("message") or update.get("edited_message") or {}
    text = (message.get("text") or "").strip()
    chat_id = (message.get("chat") or {}).get("id")

    if chat_id and text.startswith("/start"):
        try:
            send_start_message(chat_id)
        except Exception:
            logging.exception("Could not send /start response")
            # Telegram webhook is acknowledged; inspect Render logs for details.

    return jsonify({"ok": True}), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
