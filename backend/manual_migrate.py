
import asyncio
from tortoise import Tortoise, run_async
from dotenv import load_dotenv
import os

# Loyihaning asosiy papkasidagi .env faylini to'g'ridan-to'g'ri yuklash
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=dotenv_path)

# Tortoise ORM konfiguratsiyasini yuklash
# Bu tortoise_config.py faylidagi kodni takrorlaydi, lekin .env yuklanganiga ishonch hosil qiladi
async def run():
    # Ma'lumotlar bazasi URL'ini .env faylidan olish
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("XATO: DATABASE_URL .env faylida topilmadi!")
        return

    print(f"Ma'lumotlar bazasiga ulanilmoqda: {db_url}")

    await Tortoise.init(
        db_url=db_url,
        modules={'models': [
            "app.models.user",
            "app.models.kindergarten",
            "app.models.club",
            "app.models.child",
            "app.models.device",
            "app.models.attendance",
            "app.models.waiting_list",
            "app.models.payment",
            "app.models.rating",
            "app.models.ai_log",
            "app.models.analytics",
            "app.models.observation",
            "app.models.teacher_payment",
            "app.models.extra_service",
            "app.models.complaint",
            "app.models.knowledge_base_entry",
            "app.models.system_settings",
            "app.models.region",
            "app.models.district",
            "app.models.transaction",
            # "aerich.models" bu yerda kerak emas, chunki biz aerich ishlatmayapmiz
        ]}
    )

    print("Modellar yuklandi. Ma'lumotlar bazasi sxemasi yaratilmoqda...")
    
    # Bu buyruq mavjud jadvallarni o'zgartirmasdan, yangi jadvallar va ustunlarni yaratadi
    await Tortoise.generate_schemas()
    
    print("✅ Ma'lumotlar bazasi sxemasi muvaffaqiyatli yangilandi!")

if __name__ == "__main__":
    # Skriptni backend papkasidan turib ishga tushirish kerak
    # PYTHONPATH=. ../venv/bin/python manual_migrate.py
    run_async(run())

