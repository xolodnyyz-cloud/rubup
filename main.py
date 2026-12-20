import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from database import init_db
from handlers import router

logging.basicConfig(level=logging.INFO)

async def main():
    # Инициализация базы данных
    init_db()
    print("✅ База данных инициализирована")

    # Создание бота и диспетчера (aiogram 3)
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    # Убираем вебхук (лечит TelegramConflictError)
    await bot.delete_webhook(drop_pending_updates=True)

    # Чистим кнопку меню и список команд (в 3.4.1 эти методы есть)
    try:
        await bot.delete_chat_menu_button()
    except Exception as e:
        print(f"⚠️ delete_chat_menu_button: {e}")

    try:
        await bot.delete_my_commands()
    except Exception as e:
        print(f"⚠️ delete_my_commands: {e}")

    print("🤖 Бот запущен и готов к работе!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())