import requests

token = "9140375688:AAEcMdOb8PjhOxJtV43TApb-FkiYj_bth1s"
chat_id = 9119491554

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    data = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
    }

    requests.post(url, data=data)
