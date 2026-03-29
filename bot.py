from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters import Command
from aiogram import F
import asyncio

TOKEN = "8631725881:AAFW8uvcgs5gWxsnHNv-z_ybj3EN_GeKw1U"
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Для хранения "своего количества"
user_custom = {}

# --- Главное меню ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="📢 Перейти в канал", callback_data="channel")
    )
    kb.row(
        InlineKeyboardButton(text="🛍 Купить подписчиков", callback_data="buy")
    )
    kb.row(
        InlineKeyboardButton(text="❓ Помощь", callback_data="help")
    )
    await message.answer_photo(
        photo=open("Start.jpg", "rb"),
        caption=f"""👾 Добро пожаловать в CHEVIP! 👾

Привет, {message.from_user.first_name}! Рады видеть тебя у нас. 💥

❤️‍🔥 Здесь есть: ❤️‍🔥
🚀 Покупка подписчиков, просмотров и лайков
🛍 Доступные цены
🌐 Быстрый переход в канал

👇 Выбери действие 👇""",
        reply_markup=kb.as_markup()
    )

# --- Помощь ---
@dp.callback_query(F.data == "help")
async def help_menu(call: types.CallbackQuery):
    await call.message.answer(
        """📖 Инструкция по заказу:

1️⃣ Выбери платформу  
2️⃣ Выбери услугу  
3️⃣ Выбери количество  
4️⃣ Скопируй текст  
5️⃣ Напиши менеджеру 👩‍💻 @elbukaevaa

⬅ Назад для возврата"""
    )

# --- Переход в канал с загрузкой ---
@dp.callback_query(F.data == "channel")
async def channel(call: types.CallbackQuery):
    msg = await call.message.answer("❤️‍🔥 Подготовка перехода в канал ❤️‍🔥\nЗагрузка: 0%")
    for i in range(0, 101, 10):
        await asyncio.sleep(0.05)
        await bot.edit_message_text(chat_id=call.message.chat.id,
                                    message_id=msg.message_id,
                                    text=f"❤️‍🔥 Подготовка перехода в канал ❤️‍🔥\nЗагрузка: {i}%")
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="👉 Перейти", url="https://t.me/themeloveee")
    )
    kb.row(
        InlineKeyboardButton(text="⬅ Назад", callback_data="back")
    )
    await bot.edit_message_text(chat_id=call.message.chat.id,
                                message_id=msg.message_id,
                                text="Добро пожаловать в канал! 👇",
                                reply_markup=kb.as_markup())

# --- Меню платформ ---
@dp.callback_query(F.data == "buy")
async def platforms(call: types.CallbackQuery):
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="YouTube", callback_data="yt"))
    kb.row(InlineKeyboardButton(text="TikTok", callback_data="tt"))
    kb.row(InlineKeyboardButton(text="Instagram", callback_data="inst"))
    kb.row(InlineKeyboardButton(text="Telegram", callback_data="tg"))
    kb.row(InlineKeyboardButton(text="⬅ Назад", callback_data="back"))
    await call.message.answer_photo(
        photo=open("plat.jpg", "rb"),
        caption="👇 Выбери платформу 👇",
        reply_markup=kb.as_markup()
    )

# --- Меню услуг ---
@dp.callback_query(F.data.in_({"yt","tt","inst","tg"}))
async def service_menu(call: types.CallbackQuery):
    platform = call.data
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="Подписчики", callback_data=f"{platform}_sub"),
        InlineKeyboardButton(text="Просмотры", callback_data=f"{platform}_view")
    )
    kb.row(
        InlineKeyboardButton(text="Лайки", callback_data=f"{platform}_like")
    )
    kb.row(
        InlineKeyboardButton(text="⬅ Назад", callback_data="buy")
    )
    await call.message.answer(f"Выбери услугу для {platform} 👇", reply_markup=kb.as_markup())

# --- Меню количества ---
@dp.callback_query(F.data.regex(r"^(.*)_(sub|view|like)$"))
async def amount_menu(call: types.CallbackQuery):
    parts = call.data.split("_")
    platform = parts[0]
    service = parts[1]
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="100", callback_data=f"{platform}_{service}_100"),
        InlineKeyboardButton(text="500", callback_data=f"{platform}_{service}_500")
    )
    kb.row(
        InlineKeyboardButton(text="1000", callback_data=f"{platform}_{service}_1000"),
        InlineKeyboardButton(text="2500", callback_data=f"{platform}_{service}_2500")
    )
    kb.row(
        InlineKeyboardButton(text="5000", callback_data=f"{platform}_{service}_5000"),
        InlineKeyboardButton(text="Свое", callback_data=f"{platform}_{service}_custom")
    )
    kb.row(
        InlineKeyboardButton(text="⬅ Назад", callback_data="buy")
    )
    await call.message.answer_photo(
        photo=open("kol.jpg", "rb"),
        caption="Выберите количество 🤏",
        reply_markup=kb.as_markup()
    )

# --- Финальный текст при выборе количества ---
@dp.callback_query(F.data.regex(r"^(.*)_(sub|view|like)_(\d+)$"))
async def final_text(call: types.CallbackQuery):
    parts = call.data.split("_")
    platform = parts[0]
    service = parts[1]
    amount = parts[2]
    text = f"""🌐 Платформа: {platform}  
🚀 Услуга: {service}  
👥 Количество: {amount}  

❗Скопируй текст, нажав❗  
Я выбрал {platform} {service} {amount}  
Сколько стоит?"""
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="✍️ Написать менеджеру", url="https://t.me/elbukaevaa"))
    await call.message.answer(text, reply_markup=kb.as_markup())

# --- Свое количество ---
@dp.callback_query(F.data.regex(r"^(.*)_(sub|view|like)_custom$"))
async def custom_amount(call: types.CallbackQuery):
    parts = call.data.split("_")
    platform = parts[0]
    service = parts[1]
    user_custom[call.from_user.id] = (platform, service)
    await call.message.answer("Напиши своё количество:")

# --- Обработка ввода своего количества ---
@dp.message()
async def handle_custom_amount(message: types.Message):
    if message.from_user.id in user_custom:
        platform, service = user_custom.pop(message.from_user.id)
        amount = message.text
        text = f"""🌐 Платформа: {platform}  
🚀 Услуга: {service}  
👥 Количество: {amount}  

❗Скопируй текст, нажав❗  
Я выбрал {platform} {service} {amount}  
Сколько стоит?"""
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="✍️ Написать менеджеру", url="https://t.me/elbukaevaa"))
        await message.answer(text, reply_markup=kb.as_markup())

# --- Назад ---
@dp.callback_query(F.data == "back")
async def go_back(call: types.CallbackQuery):
    await cmd_start(call.message)

# --- Запуск бота ---
if __name__ == "__main__":
    import asyncio
    asyncio.run(dp.start_polling(bot))