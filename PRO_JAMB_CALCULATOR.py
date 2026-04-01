from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton, ParseMode
from telegram.ext import Updater, CommandHandler, CallbackContext
import re

TOKEN = "8758898915:AAH5rz6sSWgRdlmcELtMZP4IfcnOCDUBwMQ"

MINIAPP_LINK = "https://t.me/jambcalctitopebot/Calculattto"

def escape_markdown(text):
    escape_chars = r"_*[]()~`>#+-=|{}.!"
    return re.sub(f"([{re.escape(escape_chars)}])", r"\\\1", text)

def build_welcome(user_name):
    return (
        f"*Hello {user_name}\\! 👋*\n\n"
        "_Welcome to the PRO JAMB Calculator demo\\._\n\n"
        "This is a *JAMB calculator design* to help students adapt to the JAMB calculation system and prepare ahead\\.\n\n"
        "`Use the button below to start calculating:`\n\n"
        "Created by: @otitopepro"
    )

def build_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🧮 Calculate Now", url=MINIAPP_LINK)]
    ])

def start(update: Update, context: CallbackContext):
    user_name = escape_markdown(update.effective_user.first_name)
    update.message.reply_text(
        build_welcome(user_name),
        reply_markup=build_keyboard(),
        parse_mode=ParseMode.MARKDOWN_V2
    )

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    updater.start_polling(drop_pending_updates=True)
    updater.idle()

if __name__ == "__main__":
    main()