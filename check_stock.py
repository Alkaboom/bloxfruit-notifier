import os
import urllib.parse
import urllib.request

message = "Blox Fruits notifier test alert!\n\nThis confirms Telegram notifications are connected."
payload = urllib.parse.urlencode({"chat_id": os.environ["TELEGRAM_CHAT_ID"], "text": message}).encode()
endpoint = "https://api.telegram.org/bot" + os.environ["TELEGRAM_BOT_TOKEN"] + "/sendMessage"
urllib.request.urlopen(urllib.request.Request(endpoint, data=payload), timeout=30).read()
print(message)
