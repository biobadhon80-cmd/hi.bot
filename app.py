import os
import threading
from flask import Flask
import bot

app = Flask(name)

@app.route('/')
def health():
return "Bot is running!"

if name == "main":
threading.Thread(target=bot.bot.infinity_polling, daemon=True).start()
port = int(os.environ.get("PORT", 10000))
app.run(host='0.0.0.0', port=port)
