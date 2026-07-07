from enum import Enum
from typing import Optional, Annotated

from fastapi import FastAPI, Path, Query

from trainig_files.main_comma import EducationLevel

app = FastAPI()


class EducationLevel(str, Enum):
    SECONDARY = 'Среднее образование'
    SPECIAL = 'Среднее специальное образование'
    HIGHER = 'Высшее образование'


@app.get(
    '/{name}',
    tags=['common methods'],
    summary='Общее приветствие',
    response_description='Полная строка приветствия'
)
async def greetings(
    # Устанавливаем ограничение для path-параметра:
    name: Annotated[str, Path(min_length=2, max_length=20,
                              description='Можно вводить в любом регистре')],
    # Устанавливаем ограничение для query-параметра:
    surname: Annotated[str, Query(min_length=2, max_length=50)],
    age: Annotated[Optional[int], Query(gt=4, le=99)] = None,
    is_staff: Annotated[
            bool,
            # Добавляем параметр include_in_schema, чтобы убрать из документации:
            Query(alias='is-staff', include_in_schema=False)
        ] = False,
    education_level: Annotated[
        EducationLevel | None,
        Query(alias='education-level')
    ] = None,
) -> dict[str, str]:
    result = ' '.join([name, surname])
    result = result.title()
    if age is not None:
        result += ', ' + str(age)
    if education_level is not None:
        result += ', ' + education_level.lower()
    if is_staff:
        result += ', сотрудник'
    return {'Hello': result}
