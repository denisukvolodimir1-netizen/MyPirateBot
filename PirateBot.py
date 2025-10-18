from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils import executor

# 🔹 ТВОЙ ТОКЕН
TOKEN = "8368664039:AAGA7LsZVIN6NLdJAthF7VaPc1kSYYdA2e8"

# 🔹 ПАРОЛЬ
ACCESS_PASSWORD = "scum228"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# 🔹 Список авторизованных пользователей
authorized_users = set()


# 🔸 Главное меню
def main_menu():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(InlineKeyboardButton("📢 Канал", url="https://t.me/+vQEJUpUbu8o2M2Jl"))
    keyboard.add(
        InlineKeyboardButton("💬 Чат", url="https://t.me/+zsGYU_YQ6AM0MjRi"),
        InlineKeyboardButton("📊 Статистика", url="https://t.me/+a5Y_ZmKBfvM4OGJl"),
    )
    keyboard.add(InlineKeyboardButton("📂 Материалы", callback_data="materials"))
    keyboard.add(InlineKeyboardButton("🔥 Группа нагретых", url="https://t.me/+vAg8KBVf5zw4YWM1"))  # Новая кнопка
    return keyboard


# 🔸 Подменю Материалы
def materials_menu():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(InlineKeyboardButton("🎙 Голосовые", callback_data="voices"))
    keyboard.add(InlineKeyboardButton("👩‍🦰 Модели", callback_data="models"))
    keyboard.add(InlineKeyboardButton("💋 Содержанка", url="https://t.me/+kiwkuh8M93llNjU1"))
    keyboard.add(InlineKeyboardButton("📞 Контакты", url="https://t.me/+Pf1mgL4wyLowMDM1"))
    keyboard.add(InlineKeyboardButton("🔞 Интимки общие", url="https://t.me/+nPjEkCvzOWFmNDky"))
    keyboard.add(InlineKeyboardButton("📺 Канал", url="https://t.me/+vQEJUpUbu8o2M2Jl"))
    keyboard.add(InlineKeyboardButton("⬅️ Назад", callback_data="back_main"))
    return keyboard


# 🔸 Подменю Голосовые — каждая кнопка ведёт в свой канал
def voices_menu():
    voice_channels = {
        1: "https://t.me/+AWFBmMw8xylkYjg9",
        2: "https://t.me/voice_channel_2",
        3: "https://t.me/voice_channel_3",
        4: "https://t.me/voice_channel_4",
        5: "https://t.me/voice_channel_5",
        6: "https://t.me/voice_channel_6",
    }

    keyboard = InlineKeyboardMarkup(row_width=3)
    for num, link in voice_channels.items():
        keyboard.insert(InlineKeyboardButton(str(num), url=link))

    keyboard.add(InlineKeyboardButton("🎧 На заказ", url="https://t.me/Astralloff"))
    keyboard.add(InlineKeyboardButton("⬅️ Назад", callback_data="materials"))
    return keyboard


# 🔸 Подменю Модели (каждая со своей ссылкой)
def models_menu():
    models = {
        "Лара": "https://t.me/+SPaJ-AklQUVlZDk9",
        "Настя": "https://t.me/+RdEFnWy0rjcyYmJl",
        "Аня": "https://t.me/+Yt1C_7vo5aJmNzFl",
        "Алисса": "https://t.me/+cWPnPZ0J8spkYzNl",
        "Алина": "https://t.me/+Fu-xuxvzMGFjNjE1",
        "Маша": "https://t.me/+U3GLmNVRquxjMTA9",
        "Алёна": "https://t.me/+8LD_Ay9dCtpmNmQ1",
        "Яна": "https://t.me/+_M_IGxoq09o3YjNl",
        "Соня": "https://t.me/+po3FdnCMbF4yYzA6",
        "Марго": "https://t.me/+6TwTpSCmvz05YjYy",
        "Юля": "https://t.me/+B2I_2R0L59MxZGJi",
        "Надя": "https://t.me/+UknVUptTR-BhNzcy",
        "Илона": "https://t.me/+BiZNDJq7OxAyZTRi",
        "Вика": "https://t.me/alina_channel",
        "Марина": "https://t.me/+BiZNDJq7OxAyZTRi",
        "Вероника": "https://t.me/nastya_cnnel",
        "Ульяна": "https://t.me/ulyana_chael",
        "Даша": "https://t.me/dasha_chanl",
        "Наташа": "https://t.me/natasha_chann",
    }

    keyboard = InlineKeyboardMarkup(row_width=2)
    for name, link in models.items():
        keyboard.insert(InlineKeyboardButton(name, url=link))
    keyboard.add(InlineKeyboardButton("⬅️ Назад", callback_data="materials"))
    return keyboard


# 🔸 Команда /start
@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    user_id = message.from_user.id
    if user_id in authorized_users:
        await message.answer("👋 Добро пожаловать!", reply_markup=main_menu())
    else:
        await message.answer("🔒 Введите пароль для доступа:")


# 🔸 Проверка пароля
@dp.message_handler(lambda message: message.text)
async def check_password(message: types.Message):
    user_id = message.from_user.id

    if user_id in authorized_users:
        await message.answer("👋 Вы уже вошли!", reply_markup=main_menu())
        return

    if message.text.strip() == ACCESS_PASSWORD:
        authorized_users.add(user_id)
        await message.answer("✅ Доступ разрешён!", reply_markup=main_menu())
    else:
        await message.answer("❌ Неверный пароль! Попробуйте снова.")


# 🔸 Обработка кнопок
@dp.callback_query_handler(lambda c: c.data)
async def process_callback(callback_query: types.CallbackQuery):
    data = callback_query.data
    if data == "materials":
        await callback_query.message.edit_text("📂 Материалы:", reply_markup=materials_menu())
    elif data == "voices":
        await callback_query.message.edit_text("🎙 Голосовые:", reply_markup=voices_menu())
    elif data == "models":
        await callback_query.message.edit_text("👩‍🦰 Модели:", reply_markup=models_menu())
    elif data == "back_main":
        await callback_query.message.edit_text("👋 Добро пожаловать!", reply_markup=main_menu())


if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)