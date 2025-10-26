from aiogram import Router, types
from aiogram.filters import Command
from bot.services.api_client import get_categories, get_books
from bot.keyboards.inline import categories_keyboard, books_keyboard


router = Router()


@router.message(Command('categories'))
async def show_categories(message: types.Message):
    categories = await get_categories()
    if not categories:
        await message.answer('Категорий нет')
        return
    await message.answer('Категории:', reply_markup=categories_keyboard(categories))


@router.callback_query(lambda c: c.data.startswith('cat:'))
async def show_books_by_category(callback: types.CallbackQuery):
    cat_id = callback.data.split(':')[1]
    try:
        books = await get_books(category_id=cat_id)
        if not books.get('results'):
            await callback.message.answer('Книг в этой категории нет')
            return await callback.message.answer('Книги:', reply_markup=books_keyboard(books))
    except Exception:
        await callback.message.answer('Ошибка при загрузке книг')