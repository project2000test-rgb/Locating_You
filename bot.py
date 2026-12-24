import os
import asyncio
from urllib.parse import urlencode

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes


# GitHub Actions ke Secret se bot token lega
BOT_TOKEN = os.environ["BOT_TOKEN"]

# Tumhari live location website
WEBSITE_URL = "https://project2000test-rgb.github.io/Locating_You/"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message

    if not user or not message:
        return

    # Bot use karne wale User A ka naam
    user_name = (
        user.full_name
        or (f"@{user.username}" if user.username else None)
        or "Bot User"
    )

    # User A ki ID aur naam wala personal link
    personal_link = WEBSITE_URL + "?" + urlencode({
        "id": str(user.id),
        "name": user_name
    })

    # Share button bhi User A ka personal link share karega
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


async def run_bot():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    await app.initialize()
    await app.start()

    await app.updater.start_polling(
        drop_pending_updates=False
    )

    print("Bot is checking Telegram messages...")

    # Har GitHub Actions run mein 40 second messages check karega
    await asyncio.sleep(40)

    await app.updater.stop()
    await app.stop()
    await app.shutdown()

    print("Message check complete.")


def main():
    asyncio.run(run_bot())


if __name__ == "__main__":
    main()
