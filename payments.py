from aiogram.types import LabeledPrice
from config import CLICK_PROVIDER_TOKEN, PRICE_UZS
from texts import t


async def send_invoice(message, lang):
    await message.answer_invoice(
        title=t("invoice_title", lang),
        description=t("invoice_desc", lang),
        payload=f"sub_30_{message.from_user.id}",
        provider_token=CLICK_PROVIDER_TOKEN,
        currency="UZS",
        prices=[LabeledPrice(label=t("invoice_title", lang), amount=PRICE_UZS * 100)],
    )
