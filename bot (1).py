"""ZYRON Telegram Bot - Earn, Grow, Connect."""
import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]          # from BotFather - keep secret, server only
WEBAPP_URL = os.environ.get("WEBAPP_URL", "")  # ZYRON Mini App URL (set after hosting)

WELCOME = (
    "👋 Welcome to ZYRON!\n\n"
    "💰 Complete simple tasks and earn real rewards.\n"
    "🚀 Earn • Grow • Connect\n\n"
    "Tap the button below to open the app and start earning!"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ref = context.args[0] if context.args else None  # referral code from invite link
    buttons = []
    if WEBAPP_URL:
        url = WEBAPP_URL + (f"?ref={ref}" if ref else "")
        buttons.append([InlineKeyboardButton("🚀 Open ZYRON App", web_app=WebAppInfo(url=url))])
    buttons.append([InlineKeyboardButton("👥 Invite Friends", switch_inline_query="Join ZYRON and earn with me!")])
    await update.message.reply_text(WELCOME, reply_markup=InlineKeyboardMarkup(buttons))

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ZYRON Help\n\n/start - Open ZYRON\n/help - This message\n\n"
        "Complete tasks, earn rewards, withdraw USDT, TON & TRX."
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    print("ZYRON bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
