import os
from aerich.cli import cli

if __name__ == "__main__":
    os.environ["TORTOISE_ORM"] = "tortoise_config.TORTOISE_ORM"
    cli()
