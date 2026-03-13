import os
from app.core.config import DATABASE_URL

TORTOISE_ORM = {
    "connections": {"default": DATABASE_URL},
    "apps": {
        "models": {
            "models": [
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
                "aerich.models"
            ],
            "default_connection": "default",
        },
    },
}
