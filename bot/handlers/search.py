from aiogram import Router, types
from aiogram.filters import Command
from bot.services.api_client import get_books
from bot.keyboards.inline import books_page_keyboard
import math

router = Router()
PAGE_SIZE = 5


@router.message(Command('search'))
async def search_books(message: types.Message):
    query = message.text.split(maxsplit=1)
    if len(query) < 2:
        await message.answer('Используйте: /search <название книги>')
        return

    query = query[1].strip()
    try:
        books = await get_books(search=query)
    except Exception as e:
        print('Ошибка при поиске:', e)
        await message.answer('Ошибка при поиске книги')
        return

    if not books:
        await message.answer('Ничего не найдено')
        return
    await show_search_results(message, books, query, page=1)


async def show_search_results(message_or_callback, books, query, page):
    total_pages = math.ceil(len(books) / PAGE_SIZE)
    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE
    books_page = books[start:end]

    text = f'Результаты поиска: «{query}»\nСтраница {page}/{total_pages}'
    keyboard = books_page_keyboard(books_page, page, total_pages, prefix=f'search_{query}')

    if isinstance(message_or_callback, types.CallbackQuery):
        await message_or_callback.message.edit_text(text, reply_markup=keyboard)
    else:
        await message_or_callback.answer(text, reply_markup=keyboard)
