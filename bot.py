import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

# 🔑 Токен
TOKEN = "8416336382:AAEozFUfzTE2VUgqB0YTpYNprbEWzKSE9D0"
CHANNEL_ID = -1002574968630  # твой канал

# 📌 твой Telegram ID (узнать можно у @userinfobot)
OWNER_ID = 5136013513  

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Счётчики голосов
votes = {"like": set(), "dislike": set()}

def get_keyboard():
    """Формируем клавиатуру с обновлёнными цифрами"""
    likes = len(votes["like"])
    dislikes = len(votes["dislike"])
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=f"👍 ({likes})", callback_data="like"),
            InlineKeyboardButton(text=f"👎 ({dislikes})", callback_data="dislike")
        ]
    ])
    return keyboard

@dp.message(Command("post"))
async def create_post(message: types.Message):
    """Команда /post публикует пост в канал с кнопками"""
    if message.from_user.id != OWNER_ID:
        await message.answer("⛔ У вас нет прав создавать посты.")
        return

    text = "🔥 Новый пост!\n\nГолосуйте ниже 👇"
    await bot.send_message(
        chat_id=CHANNEL_ID,
        text=text,
        reply_markup=get_keyboard()
    )
    await message.answer("✅ Пост опубликован!")

@dp.callback_query()
async def callback_handler(call: types.CallbackQuery):
    user_id = call.from_user.id
    action = call.data

    # Убираем из обоих сетов (на случай смены голоса)
    votes["like"].discard(user_id)
    votes["dislike"].discard(user_id)

    # Добавляем в выбранный
    votes[action].add(user_id)

    # Обновляем кнопки
    await call.message.edit_reply_markup(reply_markup=get_keyboard())
    await call.answer("✅ Голос учтён!")

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
