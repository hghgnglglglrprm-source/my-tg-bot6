import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, CommandHandler
from flask import Flask
from threading import Thread
import time

# Веб-сервер чтобы бот не засыпал
app = Flask('')

@app.route('/')
def home():
    return "Бот работает!"

def run_flask():
    app.run(host='0.0.0.0', port=8080)

Thread(target=run_flask).start()

# Токен бота
TOKEN = "8757614437:AAFwaeJa8LNgBLeOKlMElDR3D4quo8Ri_04"

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context):
    await update.message.reply_text("Привет! Я твой бот 🤙 Напиши что-нибудь!")

async def reply(update: Update, context):
    text = update.message.text
    await update.message.reply_text(f"Ты написал: {text}")

# Перезапуск при ошибке
while True:
    try:
        bot = ApplicationBuilder().token(TOKEN).build()
        bot.add_handler(CommandHandler("start", start))
        bot.add_handler(MessageHandler(filters.TEXT, reply))
        bot.run_polling()
    except Exception as e:
        print(f"Ошибка: {e}")
        print("Перезапуск через 5 секунд...")
        time.sleep(5)
