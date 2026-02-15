TOKEN = "8430916056:AAHpsBoLXs1xcbOGsYbKYqvm-cjuaXG1g0k"

from telegram import *
from telegram.ext import *
from keyboards import *
from database import *

CHANNELS = ["@lagan_uzz", "@vikinguzbektilida"]

def check_user_sub(bot, user_id):
    for ch in CHANNELS:
        try:
            member = bot.get_chat_member(ch, user_id)
            if member.status in ["left", "kicked"]:
                return False
        except:
            return False
    return True


def start(update, context):
    user = update.message.from_user
    name = user.username if user.username else user.first_name

    if check_user_sub(context.bot, user.id):
        update.message.reply_text(
            f"Assalomu alaykum {name}\n\nMenyudan foydalaning:",
            reply_markup=main_menu()
        )
    else:
        update.message.reply_text(
            f"Assalomu alaykum {name}\n\nBotdan foydalanish uchun kanallarga obuna bo‘ling:",
            reply_markup=join_keyboard()
        )


def check_button(update, context):
    query = update.callback_query
    user = query.from_user

    try:
        query.answer()
    except:
        pass

    if check_user_sub(context.bot, user.id):
        query.message.edit_text(
            "✅ Obuna tasdiqlandi!\n\nMenyudan foydalaning:",
            reply_markup=main_menu()
        )
    else:
        query.answer("❌ Siz hali obuna bo‘lmadingiz!", show_alert=True)


def menu_buttons(update, context):
    query = update.callback_query

    try:
        query.answer()
    except:
        pass

    if query.data == "movie":
        query.message.reply_text("🎬 Kino kodini yuboring:")

    elif query.data == "serial":
        query.message.reply_text("📺 Serial tizimi hali qo‘shilmagan")

    elif query.data == "admin":
        keyboard = [
            [InlineKeyboardButton("Admin 1", url="https://t.me/@jaloloddin33")],
            [InlineKeyboardButton("Admin 2", url="https://t.me/murodjon_921")]
        ]
        query.message.reply_text("Adminlar:", reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data == "order":
        query.message.reply_text("📝 Kino yoki serial nomini yozing:")


def search_movie(update, context):
    user = update.message.from_user

    if not check_user_sub(context.bot, user.id):
        update.message.reply_text(
            "❌ Avval kanallarga obuna bo‘ling!",
            reply_markup=join_keyboard()
        )
        return

    code = update.message.text
    movie = get_movie(code)

    if movie:
        update.message.reply_video(movie)
    else:
        update.message.reply_text("❌ Bunday kino topilmadi")


updater = Updater(TOKEN, use_context=True)
dp = updater.dispatcher

dp.add_handler(CommandHandler("start", start))
dp.add_handler(CallbackQueryHandler(check_button, pattern="check"))
dp.add_handler(CallbackQueryHandler(menu_buttons))
dp.add_handler(MessageHandler(Filters.text, search_movie))

updater.start_polling()
updater.idle()