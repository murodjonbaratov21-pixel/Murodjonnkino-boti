TOKEN = "8567065109:AAF8aaCoK5xHYtdd1qd0Jb8MhXcsNOyHaBU"
ADMIN_IDS = [8556588732, 6040205926]

from telegram import *
from telegram.ext import *
from database import *

def start(update, context):
    if update.message.from_user.id not in ADMIN_IDS:
        return
    update.message.reply_text("Kod yuboring:")

def save(update, context):
    if update.message.from_user.id not in ADMIN_IDS:
        return
    context.user_data["code"] = update.message.text
    update.message.reply_text("Video yuboring")

def video(update, context):
    if update.message.from_user.id not in ADMIN_IDS:
        return
    code = context.user_data.get("code")
    add_movie(code, update.message.video.file_id)
    update.message.reply_text("Saqlandi")

updater = Updater(TOKEN, use_context=True)
dp = updater.dispatcher

dp.add_handler(CommandHandler("start", start))
dp.add_handler(MessageHandler(Filters.text, save))
dp.add_handler(MessageHandler(Filters.video, video))

updater.start_polling()
updater.idle()