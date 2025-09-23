from aiogram import Dispatcher

from .user_handlers import register_user_handlers
from .admin_handlers import register_admin_handlers
from .order_handlers import register_order_handlers

def register_all(dp: Dispatcher):
    register_user_handlers(dp)
    register_admin_handlers(dp)
    register_order_handlers(dp)
