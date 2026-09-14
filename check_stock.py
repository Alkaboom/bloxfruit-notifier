import os
import re
import urllib.parse
import urllib.request

WATCHED = ("Dough", "Portal", "Lightning", "Gravity", "T-Rex", "Venom", "Gas")
url = "https://r.jina.ai/http://fruityblox.com/stock"
request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(request, timeout=30).read().decode("utf-8", "ignore")
normal = re.search(r"Normal(.*?)(?:Mirage|</main>)", html, re.I | re.S)
section = normal.group(1) if normal else ""
found = [name for name in WATCHED if re.search(r"\b" + re.escape(name) + r"\b", section, re.I)]
if not found:
    print("No watched fruit in Normal stock.")
    raise SystemExit(0)
message = "Blox Fruits Normal stock alert!\n\n" + "\n".join(found) + "\n\n" + url
token = os.environ["TELEGRAM_BOT_TOKEN"].strip()
chat_id = os.environ["TELEGRAM_CHAT_ID"].strip()
payload = urllib.parse.urlencode({"chat_id": chat_id, "text": message}).encode()
endpoint = "https://api.telegram.org/bot" + token + "/sendMessage"
urllib.request.urlopen(urllib.request.Request(endpoint, data=payload), timeout=30).read()
print(message)
