from aiogram import Router, types
from aiogram.filters import Command
from bot.services.api_client import get_books, get_book_detail
from bot.keyboards.inline import books_page_keyboard
import math

router = Router()

PAGE_SIZE = 5


@router.message(Command('books'))
async def show_all_books(message: types.Message):
    books = await get_books()
    if not books:
        await message.answer('Книг нет')
        return
    await show_books_page(message, books, page=1, prefix='all')


async def show_books_page(message_or_callback, books, page, prefix):
    total_pages = math.ceil(len(books) / PAGE_SIZE)
    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE
    books_page = books[start:end]

    text = f"Страница {page}/{total_pages}"
    keyboard = books_page_keyboard(books_page, page, total_pages, prefix)

    if isinstance(message_or_callback, types.CallbackQuery):
        await message_or_callback.message.edit_text(text, reply_markup=keyboard)
    else:
        await message_or_callback.answer(text, reply_markup=keyboard)


@router.callback_query(lambda c: c.data and c.data.startswith('all_page:'))
async def paginate_all_books(callback: types.CallbackQuery):
    page = int(callback.data.split(':')[1])
    books = await get_books()
    await show_books_page(callback, books, page, prefix='all')


@router.callback_query(lambda c: c.data and c.data.startswith('cat:'))
async def books_by_category(callback: types.CallbackQuery):
    cat_id = callback.data.split(":")[1]
    books = await get_books(category_id=cat_id)
    if not books:
        await callback.message.answer('В этой категории нет книг')
        return
    await show_books_page(callback, books, page=1, prefix=f'cat{cat_id}')


@router.callback_query(lambda c: c.data and '_page:' in c.data)
async def paginate_category_books(callback: types.CallbackQuery):
    prefix, page = callback.data.split('_page:')
    page = int(page)
    cat_id = prefix.replace('cat', '')
    books = await get_books(category_id=cat_id)
    await show_books_page(callback, books, page, prefix=f'cat{cat_id}')


@router.callback_query(lambda c: c.data and '_book:' in c.data)
async def book_detail(callback: types.CallbackQuery):
    book_id = callback.data.split('_book:')[1]
    b = await get_book_detail(book_id)
    title = b.get('title') or 'Без названия'
    author = b.get('author') or 'Не указан'
    published = b.get('published_date') or '-'
    description = b.get('book_description') or '(описание отсутствует)'

    text = f'<b>{title}</b>\nАвтор: {author}\nДата: {published}\n\n{description}'
    await callback.message.answer(text, parse_mode='HTML')
