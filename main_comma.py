from enum import StrEnum

from fastapi import FastAPI
import uvicorn


class EducationLevel(StrEnum):
    SECONDARY = 'Среднее образование'
    SPECIAL = 'Среднее специальное образование'
    HIGHER = 'Высшее образование'


# Создание объекта приложения.
app = FastAPI(
    # Доступ к документации Swagger и ReDoc можно и отключить.
    # docs_url=None, redoc_url=None
)

# Декоратор, определяющий, что GET-запросы к основному URL приложения
# должны обрабатываться этой функцией.


@app.get('/')
async def read_root():
    return {'Hello': 'FastAPI'}


# отметить эндпоинт собственным тегом tags. Можно добавить несколько.
@app.get('/me', tags=['special methods'], summary='Приветствие автора')
async def hello_author():
    return {'Hello': 'dear author'}


@app.get('/tentimes')
async def tentimes(
    # Просто проаннотировав ожидаемые входящие данные FastAPI сам сериализует их при получении.
    number: int
):
    return number * 10


@app.get(
    '/{name}',
    tags=['common methods'],
    summary='Приветствие автора',
    description='Приветствие человека по имени и фамилии; '
                'опционально указывается возраст, образование '
                'и статус сотрудника',
    response_description='Полная строка приветствия'  # собственное описание ответа на запрос.
)  # собственное название для маршрута в summary. Описание в description.
async def greetings(
    name: str,
    surname: str,
    # Делает поле age необязательным для заполнения при запросе.
    age: int | None = None,
    is_staff: bool = False,
    # Тк тут ограниченный набор вариантов, на странице swagger будет выпадающий список.
    education_level: EducationLevel | None = None,
) -> dict[str, str]:
    """
    Приветствие пользователя:

    - **name**: имя
    - **surname**: фамилия
    - **age**: возраст (опционально)
    - **is_staff**: является ли пользователь сотрудником
    - **education_level**: уровень образования (опционально)
    """  # Можно указать описание эндпоинта в докстринге функции.
    result = ' '.join([name, surname])
    result = result.title()
    if age:
        result += ', ' + str(age)
    if education_level is not None:
        # Чтобы текст смотрелся грамотно,
        # переведём строку education_level в нижний регистр.
        result += ', ' + education_level.lower()
    if is_staff:
        # ...дописываем слово "сотрудник".
        result += ', сотрудник'
    return {'Hello': result}

if __name__ == '__main__':
    # Команда на запуск uvicorn. При необходимости здесь же можно указать
    #  хост, порт и другие параметры сервера.
    uvicorn.run('main:app', reload=True)
