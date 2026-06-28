import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv
import os
load_dotenv()
TOKEN = os.environ['API']
bot= Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Salem")

async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())