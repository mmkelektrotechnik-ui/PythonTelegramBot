import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

print("🔴 BOT STARTET WIRKLICH...")

TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')

if not TOKEN:
    print("❌ KEIN TOKEN IN SECRETS!")
    exit()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("✅ /start EMPFANGEN")
    await update.message.reply_text("🎉 BOT LÄUFT! Sprachbot bereit!")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("🟢 BOT LÄUFT JETZT WIRKLICH!")
app.run_polling()
