import os
from urllib.parse import urlencode

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes


BOT_TOKEN = os.environ["BOT_TOKEN"]

# Tumhari live GitHub Pages website
WEBSITE_URL = os.environ.get(
    "WEBSITE_URL",
    "https://project2000test-rgb.github.io/Locating_You/"
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message

    if not user or not message:
        return

    user_name = (
        user.full_name
        or (f"@{user.username}" if user.username else None)
        or "Bot User"
    )

    # User A ki ID aur naam ke saath personal link
    personal_link = WEBSITE_URL + "?" + urlencode({
        "id": str(user.id),
        "name": user_name
    })

    # Share button personal link hi bhejega
    share_link = "https://t.me/share/url?" + urlencode({
        "url": personal_link,
        "text": "Open this link"
    })

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "Send this link to Others",
                url=share_link
            )
        ]
    ])

    await message.reply_text(
        "Your personal link is ready:\n\n"
        f"{personal_link}\n\n"
        "Send this link to your target.",
        reply_markup=keyboard
    )


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("Bot is running...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
