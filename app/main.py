import asyncio

from handlers import register_all
from logs.settings import logger
from logs.enums import LogMessage
from loader import dp, bot
from db.session import Base, engine

register_all(dp)

async def main() -> None:
    Base.metadata.create_all(bind=engine)
    async with bot:
        await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        logger.info(LogMessage.BOT_START.value)
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info(LogMessage.BOT_STOP.value)
    except Exception as e:  # noqa: BLE001
        logger.exception(LogMessage.BOT_ERROR.value)
    finally:
        logger.info(LogMessage.BOT_EXIT.value)
