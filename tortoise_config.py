
"""
Aerich uchun maxsus Tortoise ORM konfiguratsiya fayli.
"""
from backend.app.core import config

# Aerich ushbu lug'atni topib, o'z sozlamalari uchun ishlatadi.
TORTOISE_ORM = {
    "connections": {"default": config.DATABASE_URL},
    "apps": {
        "models": {
            "models": ["backend.app.models", "aerich.models"],
            "default_connection": "default",
        },
    },
}
