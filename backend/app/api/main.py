
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from tortoise.contrib.fastapi import register_tortoise

from app.api.main_router import api_router
from app.core import config

# Define a list of all models for Tortoise ORM
# This makes the configuration more explicit and easier to manage.
APPS_MODELS = [
    "app.models.user",
    "app.models.child",
    "app.models.kindergarten",
    "app.models.club",
    "app.models.attendance",
    "app.models.payment",
    "app.models.device",
    "app.models.absence_notice",
    "app.models.ai_log",
    "app.models.analytics",
    "app.models.complaint",
    "app.models.extra_service",
    "app.models.knowledge_base_entry",
    "app.models.observation",
    "app.models.rating",
    "app.models.system_settings",
    "app.models.teacher_payment",
    "app.models.waiting_list",
    # Newly added models for territorial hierarchy
    "app.models.region",
    "app.models.district",
    # Model for payment transactions
    "app.models.transaction",
]

# Provide default values for settings that were previously in the settings object
PROJECT_NAME = "SmartDMTT API"
API_V1_STR = "/api/v1"

app = FastAPI(
    title=PROJECT_NAME,
    openapi_url=f"{API_V1_STR}/openapi.json"
)

# Set all CORS enabled origins from the config file
if config.CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in config.CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix=API_V1_STR)

register_tortoise(
    app,
    db_url=config.DATABASE_URL,
    modules={"models": APPS_MODELS},
    generate_schemas=True,
    add_exception_handlers=True,
)

@app.get("/", include_in_schema=False)
def root():
    return {"message": "SmartDMTT API is running"}
