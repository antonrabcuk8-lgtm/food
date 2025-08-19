import json
import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv

# Завантажуємо токен з .env
load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if TOKEN is None:
    print("Помилка: токен не знайдено! Перевір .env файл.")
    exit(1)

# Ініціалізація бота та диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Завантажуємо базу калорій
with open("calories.json", "r", encoding="utf-8") as f:
    calories_db = json.load(f)

# Команда /start або /help
@dp.message(Command(commands=["start", "help"]))
async def send_welcome(message: Message):
    await message.reply(
        "Привіт! Я бот для підрахунку калорій.\n"
        "Надішли назву продукту, а я скажу калорійність.",
        parse_mode='Markdown'
    )

# Обробка повідомлень з назвами продуктів
@dp.message()
async def get_calories(message: Message):
    food = message.text.lower().strip()
    if food in calories_db:
        cal = calories_db[food]
        await message.reply(
            f"{food.title()} має приблизно {cal} ккал на 100 г.",
            parse_mode='Markdown'
        )
    else:
        await message.reply(
            "Не знайдено в базі. Спробуй інший продукт.",
            parse_mode='Markdown'
        )

# Запуск бота
if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))