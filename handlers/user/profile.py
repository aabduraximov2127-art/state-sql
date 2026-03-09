from aiogram import F, Router
from aiogram.types import Message

router = Router()

@router.message(F.text == 'Profie')
async def profie(msg: Message, db):
    tg_id = msg.from_user.id
    data = await db.profile(tg_id)

    await msg.answer(
        f"Sizning ma'lumotlaringiz:\n"
        f"Ism: {data['name']}\n"
        f"Familya: {data['surename']}\n"
        f"Yosh: {data['age']}\n"
        f"Telefon Nomer: {data['phone_number']}\n"
        f"Mansab: {data['role']}"
    )