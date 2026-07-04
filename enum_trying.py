# Импортируем встроенный класс Enum:
from enum import Enum

class Fruit(Enum):
    # Синтаксис: имя = значение.
    # Значения элементов в классе Enum - неизменяемые, 
    # следовательно, имена - это константы.
    # Имена констант по PEP 8 пишутся большими буквами.
    APPLE = 110
    PEAR = 128
    PLUM = 256

# Напечатать значение для имени APPLE:
print(Fruit.APPLE.value)
# Будет выведено:
# 110

# Напечатать элемент со значением 110:
print(Fruit(110))
# Будет выведено:
# Fruit.APPLE
print(Fruit(110).name)
# Будет выведено:
# APPLE 

from enum import StrEnum, IntEnum

# Значения CMYK — это строки,
# следовательно, наследуем класс ColorCMYK от StrEnum:
class ColorCMYK(StrEnum):
    # Цвета палитры CMYK:
    CYAN = 'бирюзовый'
    MAGENTA = 'пурпурный'
    YELLOW = 'жёлтый'
    KEY = 'чёрный'

# Значения температуры — целые числа,
# следовательно, наследуем класс MeltingPoint от IntEnum:
class MeltingPoint(IntEnum):
    # Температура плавления веществ, C°:
    OXYGEN = -219
    ICE = 0
    GOLD = 1064 


@app.get('/users')
async def find_users(
    # city: str | None = Query(default='Moscow', max_length=20)

    # Аннотируем переменную city как необязательный параметр строкового типа;
    # ограничиваем длину строки до 20 символов:
    city: Annotated[str | None, Query(max_length=20)] = 'Moscow'
):