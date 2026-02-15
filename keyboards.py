from telegram import InlineKeyboardButton, InlineKeyboardMarkup

CHANNELS = [
    ("Kanal 1", "https://t.me/lagan_uzz"),
    ("Kanal 2", "https://t.me/vikinguzbektilida")
]

def join_keyboard():
    btns = []
    for name, link in CHANNELS:
        btns.append([InlineKeyboardButton(name, url=link)])
    btns.append([InlineKeyboardButton("✅ Tekshirish", callback_data="check")])
    return InlineKeyboardMarkup(btns)

def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎬 Kino qidirish", callback_data="movie")],
        [InlineKeyboardButton("📺 Serial qidirish", callback_data="serial")],
        [InlineKeyboardButton("👨‍💻 Admin bilan bog'lanish", callback_data="admin")],
        [InlineKeyboardButton("📝 Kino zakaz", callback_data="order")]
    ])