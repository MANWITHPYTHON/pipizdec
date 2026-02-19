import asyncio
import logging
import random
from datetime import time

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

# ────────────────────────────────────────────────
#     ВСТАВЬ СВОЙ ТОКЕН СЮДА (в кавычках)
# ────────────────────────────────────────────────
TOKEN = "8231617117:AAHMCJmVwfTfslIoXURNRjrNdIEPEllcTuc"   # ← замени на реальный токен

if not TOKEN or TOKEN == "123456789:AAF1b2C3d4e5f6G7h8I9j0KLMnopqrstUV":
    raise ValueError("Замени TOKEN на настоящий токен от @BotFather")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Списки для генерации сообщений
причины = [
    "ты встал слишком поздно",
    "не поел нормально",
    "опять скроллишь тикток/ютуб/хз что вместо дел",
    "начальник/препод/жизнь — конченые мудаки",
    "ты просто ленивый кусок дерьма сегодня",
    "кофе/чай/энергетик кончился",
    "планета в ретрограде у Меркурия/Сатурна/твоей совести",
    "ты третий день не мыл посуду",
    "всё вокруг хуйня, и ты в том числе",
    "просто потому что пиздец",
    "ты опять не выспался",
    "зеркало сегодня злое",
]

дополнения = [
    ", и это нормально, бывает",
    ", но завтра будет ещё пиздецовее",
    ", иди поспи, мудила",
    ", но никто и не заметит",
    ", зато внутри ты красивый (пиздеж)",
    ", держись там, боец",
    ", похуй, проживём как-нибудь",
    ", выпей воды хоть, а то сдохнешь",
    ", или не пей — мне пох",
    ", и это твой личный рекорд по хуёвости",
    ". Пиздец, братан, пиздец.",
]

# Храним chat_id пользователей, которые хотят утренний пиздец
subscribed_users = set()

@dp.message(CommandStart())
async def start(message: Message):
    chat_id = message.chat.id
    subscribed_users.add(chat_id)
    await message.answer(
        "Привет, неудачник.\n"
        "Я бот, который объяснит, почему у тебя сегодня всё хуёво.\n\n"
        "Команды:\n"
        "/why — узнать, почему пиздец\n"
        "/start — подписаться на утренний пиздец в 6:00 МСК\n"
        "Пиши /why когда хочешь страдать вручную"
    )

@dp.message(Command("why"))
async def why_handler(message: Message):
    причина = random.choice(причины)
    дополнение = random.choice(дополнения)
    текст = f"Сегодня всё хуёво, потому что {причина}{дополнение}"
    await message.answer(текст)

@dp.message()
async def echo_or_default(message: Message):
    await message.answer("Ты чё написал? Лучше напиши /why и страдай дальше.")

# Функция, которая шлёт утреннее сообщение всем подписанным
async def send_morning_fuck():
    if not subscribed_users:
        return

    причина = random.choice(причины)
    дополнение = random.choice(дополнения)
    текст = f"Доброе утро, долбоёб.\nСегодня всё хуёво, потому что {причина}{дополнение}"

    for chat_id in list(subscribed_users):
        try:
            await bot.send_message(chat_id, текст)
        except Exception as e:
            logging.error(f"Не удалось отправить пользователю {chat_id}: {e}")
            subscribed_users.discard(chat_id)

async def main():
    scheduler = AsyncIOScheduler(timezone="Europe/Moscow")
    scheduler.add_job(
        send_morning_fuck,
        CronTrigger(hour=6, minute=0, second=0, timezone="Europe/Moscow")
    )
    scheduler.start()

    logging.info("Бот запущен. Утренний пиздец запланирован на 6:00 МСК каждый день.")
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())

if __name__ == "__main__":
    asyncio.run(main())