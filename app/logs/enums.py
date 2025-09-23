from enum import Enum


class LogMessage(str, Enum):
    BOT_START = "Bot started working."
    BOT_STOP = "Bot stopped manually."
    BOT_ERROR = "Bot failed with an exception"
    BOT_EXIT = "Resources cleaned up, bot stopped."
