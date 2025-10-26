import aiohttp
from bot.config import API_URL


async def get_json(url, params=None):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params, timeout=10) as resp:
                resp.raise_for_status()
                return await resp.json()
    except aiohttp.ClientConnectorError:
        print("Ошибка: сервер недоступен.")
        return {"error": "server_unreachable"}

    except aiohttp.ClientResponseError as e:
        print(f"Ошибка ответа API: {e.status}")
        return {"error": f"response_error_{e.status}"}

    except Exception as e:
        print(f"Неизвестная ошибка: {e}")
        return {"error": "unknown_error"}


async def get_categories():
    all_results = []
    async with aiohttp.ClientSession() as session:
        url = f'{API_URL}/categories/'
        while url:
            async with session.get(url) as resp:
                data = await resp.json()
                all_results.extend(data.get('results', []))
                url = data.get('next')
        return all_results


async def get_books(category_id=None, search=None):
    params = {}
    if category_id:
        params['category'] = category_id
    if search:
        params['search'] = search

    all_results = []
    async with aiohttp.ClientSession() as session:
        url = f'{API_URL}/books/'
        while url:
            async with session.get(url, params=params) as resp:
                data = await resp.json()
                all_results.extend(data.get('results', []))
                url = data.get('next')
        return all_results


async def get_book_detail(book_id):
    async with aiohttp.ClientSession() as session:
        async with session.get(f'{API_URL}/books/{book_id}/') as resp:
            return await resp.json()
