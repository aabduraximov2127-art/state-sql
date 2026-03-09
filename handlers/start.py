from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command,CommandStart
from handlers.keybords.reply import register,menyu,menyu_admin
from filters.admin import RoleFilter

router = Router()


@router.message(CommandStart(),RoleFilter('admin'))
async def start_admin(msg:Message):
    await msg.answer(f'Assalomu Alekom {msg.from_user.first_name} ADMIN botimzga yozganingizdan xursandmiz!',reply_markup=menyu_admin())

# =================================================================
# ==================================================================
@router.message(CommandStart())
async def start_handler(msg: Message,db):
    if await db.is_user_exists(msg.from_user.id):
        await msg.answer(f'Assalomu Aleykum {msg.from_user.full_name}, Botimizga yozganingizdan xursandmiz!\nSiz avval royxatdan otgansiz ',reply_markup=menyu())
    else:
        await msg.answer('Assalomu Alekom botga yozganingizdan xursandmiz\nBotimizni qoiadalariga amal qilgan xolda royhatan otishingizni sorayaman: ',reply_markup=register())
    


