import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram import F
from aiogram.types import Message


BOT_TOKEN = "9234784033:AAEh873tkz5MfmIqkDMyDKfx_AalOiZ5GxM"


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я твой бот."
    )


@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        f"/start - приветствует.\n"
         "/help - список команд.\n"
         "/about - рассказывает о боте."
    )


@dp.message(F.text.lower() == "группа")
async def say_hi(message: Message):
    await message.answer(
        f"Твоя группа это 73-1."
    )


@dp.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer(
        f"Я бот. Буду работать с тобой на 3 месяце.\n"
         "Могу сказать, в какой группе ты находишься."
    )


@dp.message(F.text.lower() == "пока")
async def say_poka(message: Message):
    await message.answer(
        f"До свидания, {message.from_user.full_name}."
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())