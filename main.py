import asyncio
import random
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message, CallbackQuery, PreCheckoutQuery,
    InlineKeyboardMarkup, InlineKeyboardButton,
    ReplyKeyboardMarkup, KeyboardButton,
)
from config import BOT_TOKEN
from texts import t, TEXTS
import db
from payments import send_invoice
from notify import notify_admin

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

LANGS = {"ru": "🇷🇺 Русский", "en": "🇬🇧 English", "uz": "🇺🇿 O'zbekcha"}


def lang_keyboard():
    rows = [[InlineKeyboardButton(text=name, callback_data=f"lang_{code}")]
            for code, name in LANGS.items()]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def main_menu(lang):
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=t("btn_tip", lang))],
            [KeyboardButton(text=t("btn_subscribe", lang))],
            [KeyboardButton(text=t("btn_lang", lang))],
        ],
        resize_keyboard=True,
    )


def all_variants(key):
    return list(TEXTS[key].values())


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Выберите язык / Choose language / Tilni tanlang",
        reply_markup=lang_keyboard(),
    )


@dp.callback_query(F.data.startswith("lang_"))
async def choose_lang(call: CallbackQuery):
    lang = call.data.split("_")[1]
    await db.set_lang(call.from_user.id, lang)
    await call.message.answer(t("welcome", lang), reply_markup=main_menu(lang))
    await call.answer()


@dp.message(F.text.in_(all_variants("btn_lang")))
async def change_lang(message: Message):
    await message.answer(
        "Выберите язык / Choose language / Tilni tanlang",
        reply_markup=lang_keyboard(),
    )


@dp.message(F.text.in_(all_variants("btn_subscribe")))
async def subscribe(message: Message):
    lang = await db.get_lang(message.from_user.id)
    await send_invoice(message, lang)


@dp.message(F.text.in_(all_variants("btn_tip")))
async def tip(message: Message):
    lang = await db.get_lang(message.from_user.id)
    if not await db.has_sub(message.from_user.id):
        await message.answer(t("need_sub", lang))
        return
    await message.answer(random.choice(TEXTS["tips"][lang]))


@dp.pre_checkout_query()
async def pre_checkout(query: PreCheckoutQuery):
    await query.answer(ok=True)


@dp.message(F.successful_payment)
async def paid(message: Message):
    user = message.from_user
    lang = await db.get_lang(user.id)
    await db.activate_sub(user.id)
    await message.answer(t("paid_ok", lang), reply_markup=main_menu(lang))

    pay = message.successful_payment
    amount = pay.total_amount / 100
    text = (
        "💰 Новая оплата в Mind Mentor\n"
        f"Пользователь: {user.full_name} (@{user.username})\n"
        f"ID: {user.id}\n"
        f"Сумма: {amount} {pay.currency}\n"
        f"Язык: {lang}"
    )
    await notify_admin(bot, text)


async def main():
    await db.init_db()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
