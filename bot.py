import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = "8441082457:AAGQRj4quWzxqwreXmj8EKuNOJGWNV7hZBQ"

bot = Bot(TOKEN)
dp = Dispatcher()

quiz = [
    {
        "q": "Столица Франции?",
        "options": ["Берлин", "Париж", "Рим"],
        "correct": 1
    },
    {
        "q": "3 + 3 = ?",
        "options": ["5", "6", "7"],
        "correct": 1
    }
]

users = {}

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Привет! Напиши /quiz чтобы начать квиз")

@dp.message(Command("quiz"))
async def start_quiz(message: types.Message):
    users[message.from_user.id] = {"i": 0, "score": 0}
    await send_question(message.from_user.id)

async def send_question(user_id):
    q = quiz[users[user_id]["i"]]
    kb = InlineKeyboardBuilder()
    for i, option in enumerate(q["options"]):
        kb.button(text=option, callback_data=str(i))
    kb.adjust(1)

    await bot.send_message(user_id, q["q"], reply_markup=kb.as_markup())

@dp.callback_query()
async def answer(callback: types.CallbackQuery):
    user = users.get(callback.from_user.id)
    if not user:
        return

    q = quiz[user["i"]]
    if int(callback.data) == q["correct"]:
        user["score"] += 1
        await callback.answer("✅ Верно!")
    else:
        await callback.answer("❌ Неверно")

    user["i"] += 1

    if user["i"] < len(quiz):
        await send_question(callback.from_user.id)
    else:
        await bot.send_message(
            callback.from_user.id,
            f"🎉 Квиз окончен!\nРезультат: {user['score']} из {len(quiz)}"
        )
        users.pop(callback.from_user.id)

async def main():
    await dp.start_polling(bot)

asyncio.run(main())