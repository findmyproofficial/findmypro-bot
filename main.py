
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)
TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@FindMyPro"

def main_menu():
    keyboard = [
        [InlineKeyboardButton("🚀 Open FindMyPro", callback_data="app")],
        [InlineKeyboardButton("🔎 Find Services", callback_data="services")],
        [InlineKeyboardButton("💼 My Profile", callback_data="profile")],
        [InlineKeyboardButton("📋 My Tasks", callback_data="tasks")],
        [InlineKeyboardButton("🆘 Support", callback_data="support")],
        [InlineKeyboardButton("❤️ Support the Creator", callback_data="donate")],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 Subscribe to FindMyPro",
                              url="https://t.me/FindMyPro")],
        [InlineKeyboardButton("✅ I've subscribed", callback_data="check")],
    ]
    await update.message.reply_text(
        "Welcome to FindMyPro!\n\n"
        "Please subscribe to our channel to continue.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "check":
        member = await context.bot.get_chat_member(
            chat_id=CHANNEL,
            user_id=query.from_user.id
        )
        if member.status in ("member", "administrator", "creator"):
            await query.message.reply_text(
                "Welcome to FindMyPro! 🎉",
                reply_markup=main_menu()
            )
        else:
            await query.answer(
                "You haven't subscribed yet. Please subscribe first.",
                show_alert=True
            )
    elif query.data == "app":
        await query.answer("The marketplace app is being prepared.")
    elif query.data == "services":
        await query.answer("Services are being prepared.")
    elif query.data == "profile":
        await query.answer("Profile is being prepared.")
    elif query.data == "tasks":
        await query.answer("Tasks are being prepared.")
    elif query.data == "support":
        await query.answer("Support is being prepared.")
    elif query.data == "donate":
        await query.answer("Creator support is coming soon.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to FindMyPro! Use /start to open the bot.")

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
