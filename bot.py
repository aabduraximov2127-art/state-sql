from aiogram import Bot,Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio
from confing import config
from databse.dp import Database


from handlers.start import router as start_router
from handlers.register import router as register_bot
from handlers.user.profile import router as profile_router





async  def main():
    bot=Bot(token='8637729538:AAGI7E2sa3BIum5o-XHE7K5gOHvpfFvWi6s')
    dp=Dispatcher(storage=MemoryStorage())
    
    db = Database()
    await db.connection()
    dp['db']=db
    
    
    
    dp.include_router(start_router)
    dp.include_router(register_bot)
    dp.include_router(profile_router)
  
    await dp.start_polling(bot)
    
if __name__=='__main__':
    print('BOT IS START...')
    asyncio.run(main())
    