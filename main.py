from aiogram import Bot, Dispatcher, types
from asyncio import run
from functions import start_message,namaz_time
from functions import router

dp = Dispatcher()
bot = Bot("7430250555:AAHCsuF0nxujZSsItB5-uNMbSbOg0J-YIsY")


async def start():
    dp.include_router(router)
    await dp.start_polling(bot)

run(start())