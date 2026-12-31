"""ZYRON Telegram Bot - Earn, Grow, Connect."""
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

# Strip whitespace/newlines so a pasted token with a trailing line break still works.
BOT_TOKEN = os.environ["BOT_TOKEN"].strip()
WEBAPP_URL = os.environ.get("WEBAPP_URL", "").strip()
BOT_USERNAME = "ZyronAppBot"

WELCOME = (
    "👋 Welcome to ZYRON!\n\n"
    "💰 Complete simple tasks and earn real rewards.\n"
    "🚀 Earn • Grow • Connect\n\n"
    "Tap the button below to open the app and start earning!"
)


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"ZYRON bot is running")

    def log_message(self, format, *args):
        pass


def start_health_server():
    # Render Web Services must bind to $PORT, otherwise the deploy never goes live.
    port = int(os.environ.get("PORT", "10000"))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    print(f"Health server listening on port {port}")
    server.serve_forever()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ref = context.args[0] if context.args else None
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
    threading.Thread(target=start_health_server, daemon=True).start()
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    print("ZYRON bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
