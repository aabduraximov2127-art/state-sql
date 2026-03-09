from aiogram.types import ReplyKeyboardMarkup,KeyboardButton,ReplyKeyboardRemove

def register():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Register")]
        ],
        resize_keyboard=True
    )
    
#======================REGISTER===========================#
#=====================          ==========================#

def menyu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='Mahsulotlar'),KeyboardButton(text='Mening buyurtmalarim')],
            [KeyboardButton(text='Profie')],
        ],
        resize_keyboard=True
    )


def menyu_admin():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='Mahsulotlar'),KeyboardButton(text='Mening buyurtmalarim')],
            [KeyboardButton(text='Profie'),KeyboardButton(text='Admin')],
        ],
        resize_keyboard=True
    )