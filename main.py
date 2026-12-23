import logging
import os

from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = {
    int(value.strip())
    for value in os.getenv("ADMIN_IDS", "").split(",")
    if value.strip().isdigit()
}

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing. Add it to your .env file.")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("TelegramBot")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

menu = ReplyKeyboardMarkup(resize_keyboard=True)
menu.add(KeyboardButton("ℹ️ Help"))


@dp.message_handler(commands=["start"])
async def start_handler(message: types.Message):
    await message.answer(
        "नमस्ते! आपका Telegram bot चालू है।\n/help से उपलब्ध commands देखें।",
        reply_markup=menu,
    )


@dp.message_handler(commands=["help"])
@dp.message_handler(lambda message: message.text == "ℹ️ Help")
async def help_handler(message: types.Message):
    await message.answer(
        "/start — Bot शुरू करें\n"
        "/help — Help देखें\n"
        "/status — Bot status देखें"
    )


@dp.message_handler(commands=["status"])
async def status_handler(message: types.Message):
    await message.answer("✅ Bot online है।")


@dp.message_handler(commands=["admin"])
async def admin_handler(message: types.Message):
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("⛔ यह command केवल admin के लिए है।")
        return
    await message.answer("👑 Admin access verified.")


async def on_startup(_dispatcher: Dispatcher):
    logger.info("Bot started")


async def on_shutdown(_dispatcher: Dispatcher):
    logger.info("Bot stopped")
    await bot.session.close()


if __name__ == "__main__":
    executor.start_polling(
        dp,
        skip_updates=True,
        on_startup=on_startup,
        on_shutdown=on_shutdown,
    )
