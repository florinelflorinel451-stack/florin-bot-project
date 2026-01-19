from flask import Flask, request
import requests
import os
from dotenv import load_dotenv

print("📂 Current working directory:", os.getcwd())
print("🔎 Looking for .env file...")


env_path = os.path.join(os.getcwd(), ".env")
print("➡️ Expected .env path:", env_path)


load_dotenv(env_path)
print("✅ .env loaded (if exists)")
print("🔐 PAGE_ACCESS_TOKEN =", os.getenv("PAGE_ACCESS_TOKEN"))
print("🔐 VERIFY_TOKEN =", os.getenv("VERIFY_TOKEN"))

app = Flask(__name__)

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")

def send_message(recipient_id, text):
    url = f"https://graph.facebook.com/v24.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"
    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": text}
    }
    print("📤 Trimit mesaj către:", recipient_id)
    print("📦 Payload trimis:", payload)
    print("🌐 URL:", url)

    response = requests.post(url, json=payload)
    print("Status:", response.status_code)
    print("Response:", response.text)


@app.route('/')
def home():
    return "Botul Flask funcționează!"

@app.route("/webhook", methods=["GET"])
def verify():
    # verificare webhook
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Invalid verification token"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    print("📩 Webhook payload primit:", data)
    if data:
        print("Webhook received message:", data)

        if "entry" in data:
            for entry in data["entry"]:
                if "messaging" in entry:
                    for event in entry["messaging"]:
                        if "message" in event and "text" in event["message"]:
                            sender_id = event["sender"]["id"]
                            text = event["message"]["text"].lower()

                            # Detectăm dacă e întrebare
                            if "?" in text or text.startswith(("ce", "cum", "de ce", "unde", "cine", "când", "cat")):
                                reply = "Încerc să te ajut. Poți fi mai specific?"
                            elif "salut" in text or "hello" in text:
                                reply = "Hello!!How can i help you??"
                            else:
                                reply = "I dont understand."

                            send_message(sender_id, reply)
    else:
        print("No data received")

    return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(port=5000)