from aiogram.filters import CommandStart, Command
from aiogram import F, Router
from aiogram.types import Message, CallbackQuery

from src.keyboards import reply_button, inline_button, inline_button2


router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я твой бот.",
        reply_markup=reply_button
    )
    print(f"Пользователь {message.from_user.full_name} нажал на кнопку /start в...")


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        f"/start - приветствует.\n"
         "/help - список команд.\n"
         "/about - рассказывает о боте.\n"
         "/docs - ссылки на документацию языков программирования",
         reply_markup=inline_button
    )


@router.message(Command("docs"))
async def cmd_docs(message: Message):
    await message.answer("Выберите язык, чтобы перейти к официальный документации:",
                         reply_markup=inline_button2)


@router.callback_query(F.data == "start_quis")
async def quiz_start(callback: CallbackQuery):
    await callback.answer("Игра начинается.", show_alert=True)
    await callback.message.answer("Начинаем игру.")


@router.message(F.text.lower() == "группа")
async def say_hi(message: Message):
    await message.answer(
        f"Твоя группа это 73-1."
    )


@router.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer(
        f"Я бот. Буду работать с тобой на 3 месяце.\n"
         "Могу сказать, в какой группе ты находишься."
    )


@router.message(F.text.lower() == "пока")
async def say_poka(message: Message):
    await message.answer(
        f"До свидания, {message.from_user.full_name}."
    )


@router.message(F.text == "Каталог")
async def cmd_catalog(message: Message):
    await message.answer("Держи свой каталог.")


@router.message(F.text == "Python")
async def cmd_python(message: Message):
    await message.answer("Python — это популярный интерпретируемый язык программирования.\n"
                         "Он относится к классу высокоуровневых объектно-ориентированных.\n"
                         "Главное достоинство Пайтон в его простоте. В языке используется меньше строчек для создания одного и того же действия, читать код легче.")


@router.message(F.text == "Java")
async def cmd_java(message: Message):
    await message.answer("Java – это объектно-ориентированный язык программирования, который был разработан в середине 90-х годов.\n"
                         "Он относится к типизированным языкам общего назначения. Эта система считается универсальной: она может работать на любых платформах и с разными приложениями.\n"
                         "В основу Java легли ранее появившиеся С и С++, но разработчики намеренно упростили его, чтобы повысить порог входа для программистов.")


@router.message(F.text == "JavaScript")
async def cmd_javascript(message: Message):
    await message.answer("JavaScript — это язык программирования, который в первую очередь применяют в вебе.\n"
                         "С его помощью сайты делают интерактивными: добавляют всплывающие окна, анимацию, кнопки лайков и формы для отправки информации.\n"
                         "Его ещё называют главным языком фронтенда — «лицевой» стороны сайта, с которой взаимодействуют пользователи.")


@router.message()
async def sai_hi(message: Message):
    await message.answer(f"Ты написал так: {message.text}.")
