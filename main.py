import discord
from discord.ext import commands
import os
from flask import Flask
import threading

# ตั้งค่า Intents (สำคัญ: ต้องเปิดใน Developer Portal ด้วย)
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# --- ส่วนของ Modal และ Select Menu (จากโค้ดก่อนหน้า) ---
# [นำโค้ด class MessageModal และ ChannelSelect จากคำตอบก่อนหน้ามาวางที่นี่]

# --- ส่วนของ Web Server สำหรับ Render ---
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_server():
    app.run(host='0.0.0.0', port=10000)

if __name__ == "__main__":
    # รัน Web Server ใน Background
    threading.Thread(target=run_server).start()
    # รันบอท Discord
    bot.run(os.environ['TOKEN'])