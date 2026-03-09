from aiogram.fsm.state import StatesGroup,State

class Register(StatesGroup):
    name=State()
    surname=State()
    age=State()
    phone_number=State()