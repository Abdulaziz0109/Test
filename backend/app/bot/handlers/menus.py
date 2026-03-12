"""
SmartDMTT v4.0 — Bot menyulari
Barcha tugmalar handlerlar bilan AYNAN mos.
"""
from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
)


def get_greeting(name: str) -> str:
    return f"Xush kelibsiz, <b>{name}</b>!"


def _parse_role(role: str) -> str:
    roles = [r.strip().lower() for r in (role or "guest").split(",")]
    priority = ["admin", "boshliq", "mmtb_boshligi", "iqtisodchi",
                "director", "teacher", "togarak_rahbari", "oqituvchi", "parent", "guest"]
    for p in priority:
        if p in roles:
            return p
    return roles[0] if roles else "guest"


def get_menu_keyboard(role: str) -> ReplyKeyboardMarkup:
    r = _parse_role(role)

    if r == "guest":
        return ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text="👨‍👩‍👧 Ota-ona"), KeyboardButton(text="👤 Mehmon")],
        ], resize_keyboard=True)

    elif r == "parent":
        return ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text="👶 Bolam"), KeyboardButton(text="💰 To'lov")],
            [KeyboardButton(text="📅 Davomat"), KeyboardButton(text="👤 Profil")],
            [KeyboardButton(text="🤖 AI Yordam")],
        ], resize_keyboard=True)

    elif r in ("teacher", "togarak_rahbari", "oqituvchi"):
        return ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text="📚 To'garaklarim"), KeyboardButton(text="📋 Davomat")],
            [KeyboardButton(text="📊 Hisobot"), KeyboardButton(text="🤖 AI Yordam")],
            [KeyboardButton(text="👤 Profil")],
        ], resize_keyboard=True)

    elif r == "director":
        return ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text="🏫 Bog'cha holati"), KeyboardButton(text="📊 Statistika")],
            [KeyboardButton(text="👨‍🏫 Xodimlar"), KeyboardButton(text="👶 Bolalar")],
            [KeyboardButton(text="💰 Moliya"), KeyboardButton(text="📢 E'lon")],
            [KeyboardButton(text="🤖 AI Tahlil"), KeyboardButton(text="👤 Profil")],
        ], resize_keyboard=True)

    elif r in ("boshliq", "mmtb_boshligi"):
        return ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text="📊 Statistika"), KeyboardButton(text="🏫 Bog'chalar")],
            [KeyboardButton(text="👩‍🏫 Muallimlar"), KeyboardButton(text="💰 Moliya")],
            [KeyboardButton(text="⚠️ Anomaliyalar"), KeyboardButton(text="📣 E'lon")],
            [KeyboardButton(text="📨 Broadcast"), KeyboardButton(text="👤 Profil")],
        ], resize_keyboard=True)

    elif r == "iqtisodchi":
        return ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text="💰 Oylik hisobot"), KeyboardButton(text="❌ Qarzdorlar")],
            [KeyboardButton(text="📊 Statistika"), KeyboardButton(text="👤 Profil")],
        ], resize_keyboard=True)

    elif r == "admin":
        return ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text="👥 Foydalanuvchilar"), KeyboardButton(text="🏫 Bog'chalar")],
            [KeyboardButton(text="📊 Statistika"), KeyboardButton(text="🤖 AI Jurnal")],
            [KeyboardButton(text="📣 Broadcast"), KeyboardButton(text="🔧 Tizim")],
            [KeyboardButton(text="🔬 AI Test"), KeyboardButton(text="👤 Profil")],
        ], resize_keyboard=True)

    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="👨‍👩‍👧 Ota-ona"), KeyboardButton(text="👤 Mehmon")],
    ], resize_keyboard=True)


def get_webapp_button(webapp_url: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(
            text="📱 WebApp ni ochish",
            web_app=WebAppInfo(url=webapp_url)
        )
    ]])
