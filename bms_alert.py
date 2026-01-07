import requests
import time
import os

# 🔐 PASTE YOUR NEW TOKEN HERE (after revoking old one)
BOT_TOKEN = "7811373160:AAGGsLhswHjItIN_ge8HOojJeyiUNLIpFBU"

# 👤 Your Telegram Chat ID
CHAT_ID = "6292860397"

# 🎬 BookMyShow Raja Saab URL (Vizianagaram)
MOVIE_URL = "https://in.bookmyshow.com/movies/vizianagaram/the-raja-saab/ET00383697"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def send_telegram_alert():
    message = (
        "🎉🎬 RAJA SAAB TICKETS ARE LIVE!\n\n"
        "🔥 Hurry up & book now:\n"
        f"{MOVIE_URL}"
    )
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }
    requests.post(url, data=payload)

def check_ticket_status():
    response = requests.get(MOVIE_URL, headers=HEADERS, timeout=10)
    page_text = response.text.lower()

    if "book tickets" in page_text or "book now" in page_text:
        return True
    return False

print("🚀 Raja Saab Ticket Alert Bot is RUNNING...")

while True:
    try:
        if check_ticket_status():
            send_telegram_alert()
            print("✅ Tickets opened! Alert sent.")
            break
        else:
            print("⏳ Still not open... checking again.")
    except Exception as e:
        print("⚠️ Error:", e)

    time.sleep(5)  # check every 5 seconds
