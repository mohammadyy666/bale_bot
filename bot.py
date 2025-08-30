import requests
import time

TOKEN = 'توکن_ربات_شما'
CHAT_ID = 'شناسه_چت_شما'

def send_message(text):
    url = f'https://api.bale.ai/bot{TOKEN}/sendMessage'
    data = {
        'chat_id': CHAT_ID,
        'text': text
    }
    requests.post(url, json=data)

while True:
    send_message("سلام محمد! این پیام خودکار از ربات بله است.")
    time.sleep(3600)  # هر یک ساعت یک پیام ارسال می‌کند
