from aiogram import Bot, Dispatcher, F
from stateforms import router as staterout
from aiogram import Router

bot = Bot
dp = Dispatcher

dp.include_router(staterout)