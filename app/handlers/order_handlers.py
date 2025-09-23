from aiogram import Router, Dispatcher

router = Router()

def register_order_handlers(dp: Dispatcher):
    dp.include_router(router)
