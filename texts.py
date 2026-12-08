TEXTS = {
    "choose_lang": {
        "ru": "Выберите язык",
        "en": "Choose your language",
        "uz": "Tilni tanlang",
    },
    "welcome": {
        "ru": "Добро пожаловать в Mind Mentor! Я помогу вам развиваться каждый день.",
        "en": "Welcome to Mind Mentor! I will help you grow every day.",
        "uz": "Mind Mentor'ga xush kelibsiz! Men sizga har kuni rivojlanishda yordam beraman.",
    },
    "btn_subscribe": {
        "ru": "💳 Оформить подписку",
        "en": "💳 Subscribe",
        "uz": "💳 Obuna bo'lish",
    },
    "btn_tip": {
        "ru": "💡 Совет дня",
        "en": "💡 Tip of the day",
        "uz": "💡 Kun maslahati",
    },
    "btn_lang": {
        "ru": "🌐 Сменить язык",
        "en": "🌐 Change language",
        "uz": "🌐 Tilni o'zgartirish",
    },
    "invoice_title": {
        "ru": "Подписка Mind Mentor",
        "en": "Mind Mentor subscription",
        "uz": "Mind Mentor obunasi",
    },
    "invoice_desc": {
        "ru": "Доступ к урокам и советам на 30 дней",
        "en": "Access to lessons and tips for 30 days",
        "uz": "30 kunlik darslar va maslahatlarga kirish",
    },
    "paid_ok": {
        "ru": "✅ Оплата прошла! Подписка активна 30 дней.",
        "en": "✅ Payment received! Subscription is active for 30 days.",
        "uz": "✅ To'lov qabul qilindi! Obuna 30 kun faol.",
    },
    "need_sub": {
        "ru": "🔒 Это доступно по подписке. Нажмите «Оформить подписку».",
        "en": "🔒 This is for subscribers. Tap Subscribe.",
        "uz": "🔒 Bu faqat obunachilar uchun. «Obuna bo'lish» tugmasini bosing.",
    },
    "tips": {
        "ru": ["Начните день с одной маленькой цели.", "Прогресс важнее идеала.", "Запишите три вещи, за которые вы благодарны."],
        "en": ["Start your day with one small goal.", "Progress beats perfection.", "Write down three things you are grateful for."],
        "uz": ["Kunni bitta kichik maqsad bilan boshlang.", "Taraqqiyot mukammallikdan muhimroq.", "Minnatdor bo'lgan uchta narsani yozing."],
    },
}


def t(key, lang):
    return TEXTS[key].get(lang, TEXTS[key]["ru"])
