import aiosqlite
from datetime import datetime, timedelta

DB = "mindmentor.db"


async def init_db():
    async with aiosqlite.connect(DB) as db:
        await db.execute(
            "CREATE TABLE IF NOT EXISTS users ("
            "user_id INTEGER PRIMARY KEY, lang TEXT DEFAULT 'ru', sub_until TEXT)"
        )
        await db.commit()


async def get_lang(user_id):
    async with aiosqlite.connect(DB) as db:
        cur = await db.execute("SELECT lang FROM users WHERE user_id=?", (user_id,))
        row = await cur.fetchone()
        return row[0] if row else "ru"


async def set_lang(user_id, lang):
    async with aiosqlite.connect(DB) as db:
        await db.execute(
            "INSERT INTO users (user_id, lang) VALUES (?, ?) "
            "ON CONFLICT(user_id) DO UPDATE SET lang=excluded.lang",
            (user_id, lang),
        )
        await db.commit()


async def activate_sub(user_id, days=30):
    until = (datetime.now() + timedelta(days=days)).isoformat()
    async with aiosqlite.connect(DB) as db:
        await db.execute(
            "INSERT INTO users (user_id, sub_until) VALUES (?, ?) "
            "ON CONFLICT(user_id) DO UPDATE SET sub_until=excluded.sub_until",
            (user_id, until),
        )
        await db.commit()


async def has_sub(user_id):
    async with aiosqlite.connect(DB) as db:
        cur = await db.execute("SELECT sub_until FROM users WHERE user_id=?", (user_id,))
        row = await cur.fetchone()
        if not row or not row[0]:
            return False
        return datetime.fromisoformat(row[0]) > datetime.now()
