from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram import Router, F
from aiogram.types.message import Message
import datetime

router = Router

class Task_new(StatesGroup):
    title = State()
    description = State()
    category = State()
    ude_date = State()
    user_id = State()

@router.message(F.text == "Создать задачу")
async def new_task(message:Message, state:FSMContext):
    await message.answer(text="Введите заголовок заметки")
    await state.set_state(Task_new.title)

@router.message(Task_new.title)
async def fsm_title(message:Message, state:FSMContext):
    await state.set_data(title = message.text)
    await message.answer(text="Введите текст заметки")
    await state.set_state(description = Task_new.description)

@router.message(Task_new.description)
async def fsm_description(message:Message, state:FSMContext):
    await state.set_data(description = Task_new.description)
    await message.answer(text="Введите категорию заметки, или оставьте поле пустым")
    await state.set_state(Task_new.category)

@router.message(Task_new.category)
async def fsm_category(message:Message, state:FSMContext):
    await state.set_data(category = Task_new.category)
    await message.answer(text="Введите время напоминания в формате ДД.ММ.ГГГГ ЧЧ:ММ. Часы по 24-му формату")
    await state.set_state(Task_new.ude_date)

def format_date(date):
    edit_date = datetime.datetime.strptime(date, "%d.%m.%Y %H:%M")
    return edit_date

@router.message(Task_new.ude_date)
async def fsm_ude_date(message:Message, state:FSMContext):
    try:
        date_edit = message.text
        my_date = format_date(date=date_edit)
        await state.set_data(my_date = Task_new.ude_date)
    except ValueError:
        await message.answer(text="Ошибка формата даты! Используйте формат: ДД.ММ.ГГГГ ЧЧ:MM")

