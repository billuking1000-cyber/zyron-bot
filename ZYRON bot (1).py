"""ZYRON Telegram Bot - Earn, Grow, Connect."""
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

# Strip whitespace/newlines so a pasted token with a trailing line break still works.
BOT_TOKEN = os.environ["BOT_TOKEN"].strip()
WEBAPP_URL = (os.environ.get("WEBAPP_URL") or os.environ.get("RENDER_EXTERNAL_URL") or "").strip()
BOT_USERNAME = "ZyronAppBot"

WELCOME = (
    "👋 Welcome to ZYRON!\n\n"
    "💰 Complete simple tasks and earn real rewards.\n"
    "🚀 Earn • Grow • Connect\n\n"
    "Tap the button below to open the app and start earning!"
)


MINI_APP_HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ZYRON</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
body{margin:0;font-family:system-ui,sans-serif;background:#070b1d;color:#fff;padding:20px}
.card{background:linear-gradient(145deg,#172554,#312e81);border:1px solid #ffffff2a;border-radius:24px;padding:22px;margin:14px 0;box-shadow:0 18px 40px #0008}
.logo{font-size:42px;font-weight:900;letter-spacing:3px}.gold{color:#fbbf24}
.balance{font-size:34px;font-weight:800}.muted{color:#c7d2fe}
button{width:100%;padding:15px;border:0;border-radius:16px;background:linear-gradient(90deg,#2563eb,#7c3aed);color:white;font-size:17px;font-weight:700}
.row{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid #ffffff1f}
</style></head><body>
<div class="logo">ZYR<span class="gold">ON</span></div>
<p class="muted">Earn • Grow • Connect</p>
<div class="card"><div class="muted">Welcome</div><h2 id="name">ZYRON User</h2>
<div class="muted">Balance</div><div class="balance">$0.00</div></div>
<div class="card"><h3>Available Tasks</h3>
<div class="row"><span>Telegram Join</span><b>Soon</b></div>
<div class="row"><span>YouTube Subscribe</span><b>Soon</b></div>
<div class="row"><span>Instagram Follow</span><b>Soon</b></div></div>
<button onclick="Telegram.WebApp.close()">Close App</button>
<script>
const tg=window.Telegram.WebApp; tg.ready(); tg.expand();
const u=tg.initDataUnsafe&&tg.initDataUnsafe.user;
if(u) document.getElementById('name').textContent=u.first_name||'ZYRON User';
</script></body></html>"""


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = MINI_APP_HTML.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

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
