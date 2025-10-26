import os
import asyncio
from aiogram import Bot, Dispatcher
from bot.handlers import start, categories, books, search


async def main():
    bot = Bot(token=os.getenv('API_TOKEN'))
    dp = Dispatcher()
    dp.include_router(start.router)
    dp.include_router(books.router)
    dp.include_router(categories.router)
    dp.include_router(search.router)

    print('Бот запущен.')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
