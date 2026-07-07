# schemas.py

import re
from enum import Enum
from typing import Optional, Self, Union

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator
)


class EducationLevel(str, Enum):
    SECONDARY = 'Среднее образование'
    SPECIAL = 'Среднее специальное образование'
    HIGHER = 'Высшее образование'


class Person(BaseModel):
    name: str = Field(
        min_length=2, max_length=20,
        title='Полное имя', description='Поле без учета регистра'
    )
    surname: Union[str, list[str]]
    age: Optional[int] = Field(None, gt=4, le=99)
    is_staff: bool = Field(False, alias='is-staff')
    education_level: Optional[EducationLevel] = None

    # Добавляем ConfigDict с настройкой
    # "убрать лишние пробелы в строковых значениях".
    model_config = ConfigDict(
        str_strip_whitespace=True,
    )

    # Передаём в декоратор имена полей, которые нужно проверить.
    # @field_validator('имя_поля')
    @field_validator('name', 'surname')
    # Первый параметр функции-валидатора должен называться строго cls.
    # Во второй параметр передаётся значение проверяемого поля.
    # Этот параметр можно назвать как угодно.
    def cannot_be_numbers(cls, value: str):
        # Используем встроенную в Python инструкцию assert,
        # в ней указывают проверяемое условие.
        # Опционально указывается сообщение об ошибке (оно будет показано,
        # если условие не выполняется).
        # Выражение assert not value.isnumeric() ожидает,
        # что значение value окажется НЕ числом.
        assert not value.isnumeric(), 'Имя или фамилия не могут быть числом'
        # Если проверка пройдена, возвращаем значение поля.
        return value

    # Декоратор в режиме after:
    @model_validator(mode='after')
    # В параметры передаётся экземпляр класса Person.
    # Он же и возвращается: Self.
    def using_different_languages(self) -> Self:
        # Объединяем все фамилии в единую строку.
        surname = ''.join(self.surname)
        # Объединяем имя и строку из фамилий в единую строку.
        checked_value = self.name + surname
        # Ищем хотя бы одну кириллическую букву в строке
        # и хотя бы одну латинскую букву.
        # Флаг re.IGNORECASE указывает на то, что регистр не важен.
        if (re.search('[а-я]', checked_value, re.IGNORECASE)
            and re.search('[a-z]', checked_value, re.IGNORECASE)):
            error = 'Пожалуйста, не смешивайте русские и латинские буквы'
            raise ValueError(error)
        # Если проверка пройдена, возвращается экземпляр класса Person,
        # который был получен на вход.
        return self 