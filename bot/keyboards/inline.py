from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def categories_keyboard(categories):
    buttons = [
        [InlineKeyboardButton(text=c['category_name'], callback_data=f'cat:{c["id"]}')]
        for c in categories
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def books_keyboard(books):
    buttons = [
        [InlineKeyboardButton(text=b['title'], callback_data=f'book:{b["id"]}')]
        for b in books
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def books_page_keyboard(books, page, total_pages, prefix):
    buttons = [
        [InlineKeyboardButton(text=b['title'], callback_data=f'{prefix}_book:{b["id"]}')]
        for b in books
    ]

    nav_buttons = []
    if page > 1:
        nav_buttons.append(InlineKeyboardButton(text='Назад', callback_data=f'{prefix}_page:{page-1}'))
    if page < total_pages:
        nav_buttons.append(InlineKeyboardButton(text='Далее', callback_data=f'{prefix}_page:{page+1}'))

    if nav_buttons:
        buttons.append(nav_buttons)

    return InlineKeyboardMarkup(inline_keyboard=buttons)