import os
import urllib.parse
import urllib.request

message = "Blox Fruits notifier test alert!\n\nThis confirms Telegram notifications are connected."
token = os.environ["TELEGRAM_BOT_TOKEN"].strip()
chat_id = os.environ["TELEGRAM_CHAT_ID"].strip()
payload = urllib.parse.urlencode({"chat_id": chat_id, "text": message}).encode()
endpoint = "https://api.telegram.org/bot" + token + "/sendMessage"
urllib.request.urlopen(urllib.request.Request(endpoint, data=payload), timeout=30).read()
print(message)
