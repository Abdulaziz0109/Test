from tortoise import Tortoise, run_async
from tortoise_config import TORTOISE_ORM

async def init():
    await Tortoise.init(
        config=TORTOISE_ORM
    )
    await Tortoise.generate_schemas()

if __name__ == "__main__":
    run_async(init())
