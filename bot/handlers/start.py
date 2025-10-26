from aiogram import Router, types
from aiogram.filters import Command

router = Router()


@router.message(Command('start'))
async def start(message: types.Message):
    await message.answer(
        'Приветствую! Это бот-каталог. \n\n'
        'Команды: \n'
        '/categories - категории\n'
        '/books - все книги\n'
        '/search <название> - поиск книг'
    )