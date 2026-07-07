from typing import Annotated

# Импортируем классы APIRouter и Body.
from fastapi import APIRouter, Body

from app.schemas.schemas import Person

# Создаём объект роутера.
router = APIRouter()

# Декоратор получаем из объекта роутера, а не из объекта приложения app.
@router.post('/hello')
async def greetings(
    person: Annotated[Person, Body()]
) -> dict[str, str]:
    if isinstance(person.surname, list):
        surnames = ' '.join(person.surname)
    else:
        surnames = person.surname
    result = ' '.join([person.name, surnames])
    result = result.title()    
    if person.age is not None:
        result += ', ' + str(person.age)
    if person.education_level is not None:
        result += ', ' + person.education_level.lower()
    if person.is_staff:
        result += ', сотрудник'
    return {'Hello': result}