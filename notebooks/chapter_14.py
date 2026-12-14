# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
# ruff: noqa: RUF002
"""Ukrainian translation of Think Python, Chapter 14, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    from copy import copy

    import marimo as mo



@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_13.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_15.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Класи й функції

    Власний тип дає змогу об'єднати дані, які описують одне поняття.
    У цьому розділі створимо клас `Time`, розглянемо змінювані об'єкти та напишемо функції для роботи з часом.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Власні типи

    **Клас** — це визначений програмістом тип.
    Об'єкт класу `Time` матиме атрибути години, хвилини й секунди.
    """)


@app.class_definition
class Time:
    """Represents a time of day."""


@app.cell
def _():
    lunch_time = Time()
    type(lunch_time).__name__
    return (lunch_time,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Атрибути — це значення, пов'язані з конкретним об'єктом. Їх читають і змінюють через крапку.
    """)


@app.cell
def _(lunch_time):
    lunch_time.hour = 11
    lunch_time.minute = 59
    lunch_time.second = 1
    lunch_time.hour, lunch_time.minute, lunch_time.second


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Форматувач `:02d` показує ціле число щонайменше двома цифрами:
    """)


@app.cell
def _(lunch_time):
    formatted_lunch = f"{lunch_time.hour:02d}:{lunch_time.minute:02d}:{lunch_time.second:02d}"
    formatted_lunch


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція може отримати об'єкт і прочитати його атрибути:
    """)


@app.function
def format_time(time: Time) -> str:  # noqa: D103
    return f"{time.hour:02d}:{time.minute:02d}:{time.second:02d}"


@app.cell
def _(lunch_time):
    format_time(lunch_time)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `make_time` створює об'єкт, заповнює його атрибути й повертає посилання на нього.
    """)


@app.function
def make_time(hour: int, minute: int, second: int) -> Time:  # noqa: D103
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time


@app.cell
def _():
    constructed_time = make_time(11, 59, 1)
    format_time(constructed_time)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Об'єкти змінюються

    Об'єкти змінювані: якщо функція отримує об'єкт і змінює його атрибути, зміни видно через усі посилання на цей самий об'єкт.
    Спочатку додамо тривалість без обробки переходу через межу години.
    """)


@app.function
def add_duration_naively(time: Time, hours: int, minutes: int, seconds: int) -> None:
    """Додає тривалість без нормалізації переносу."""
    time.hour += hours
    time.minute += minutes
    time.second += seconds


@app.cell
def _():
    naive_start = make_time(9, 40, 0)
    add_duration_naively(naive_start, 1, 32, 0)
    format_time(naive_start)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Результат має хвилини понад `59`. Прототип корисний для перевірки ідеї, але потрібно нормалізувати час.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Копіювання

    Модуль `copy` створює поверхневу копію об'єкта.
    Функція, яка працює з копією, може повернути новий результат і не змінити аргумент.
    """)


@app.cell
def _():
    original_time = make_time(9, 20, 0)
    copied_time = copy(original_time)
    format_time(original_time), format_time(copied_time), original_time is copied_time
    return copied_time, original_time


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Стандартне порівняння об'єктів без власного `__eq__` перевіряє їхню ідентичність, а не рівність атрибутів.
    """)


@app.cell
def _(copied_time, original_time):
    are_times_equal = original_time == copied_time
    are_times_equal


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Чисті функції

    Чиста функція не змінює свої аргументи й не має побічних ефектів.
    Щоб додавати час без зміни початкового об'єкта, працюватимемо з його значенням у секундах.
    """)


@app.function
def time_to_seconds(time: Time) -> int:  # noqa: D103
    return (time.hour * 60 + time.minute) * 60 + time.second


@app.function
def seconds_to_time(seconds: int) -> Time:  # noqa: D103
    seconds %= 24 * 60 * 60
    minutes, second = divmod(seconds, 60)
    hour, minute = divmod(minutes, 60)
    return make_time(hour, minute, second)


@app.function
def increment_time(time: Time, hours: int, minutes: int, seconds: int) -> None:  # noqa: D103
    updated_seconds = time_to_seconds(time) + (hours * 60 + minutes) * 60 + seconds
    updated_time = seconds_to_time(updated_seconds)
    time.hour = updated_time.hour
    time.minute = updated_time.minute
    time.second = updated_time.second


@app.function
def add_time(time: Time, hours: int, minutes: int, seconds: int) -> Time:  # noqa: D103
    result = copy(time)
    increment_time(result, hours, minutes, seconds)
    return result


@app.cell
def _():
    movie_start = make_time(9, 40, 0)
    movie_end = add_time(movie_start, 1, 32, 0)
    format_time(movie_start), format_time(movie_end)
    return movie_end, movie_start


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Час нормалізовано до доби: зайві секунди переходять у хвилини, хвилини — у години, а після `23:59:59` відлік починається знову.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Розробка через прототип

    Підхід «прототип і виправлення» починається з простої версії, яку поступово уточнюють.
    Перетворення часу на ціле число переводить задачу з арифметики за основою `60` до звичайного додавання.
    """)


@app.cell
def _(movie_end):
    time_to_seconds(movie_end)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція зворотного перетворення використовує `divmod`, щоб отримати години, хвилини й секунди:
    """)


@app.cell
def _():
    converted_time = seconds_to_time(3661)
    converted_time.hour, converted_time.minute, converted_time.second


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Розробка від задуму

    Інший підхід — спершу побачити математичну структуру задачі.
    Години, хвилини й секунди утворюють число в системі числення з основою `60`, тож перенесення можна доручити цілочисельному діленню.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Функції `type`, `isinstance`, `hasattr` і `vars` допомагають досліджувати тип об'єкта, його атрибути та значення.
    """)


@app.cell
def _(movie_start):
    type(movie_start).__name__, isinstance(movie_start, Time), hasattr(movie_start, "hour"), vars(movie_start)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **клас:** визначений програмістом тип;

    **екземпляр:** об'єкт, створений на основі класу;

    **атрибут:** змінна, пов'язана з об'єктом;

    **чиста функція:** функція без побічних ефектів, яка не змінює аргументів;

    **прототип і виправлення:** розробка через поступове вдосконалення початкової версії;

    **розробка від задуму:** планування рішення до написання основного коду.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    Обговоріть різницю між класом і типом, об'єктом і екземпляром, змінною й атрибутом.
    Також порівняйте чисті функції з функціями, що змінюють аргументи, та запитайте про форматувачі f-рядків.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: різниця між часами

    Реалізуйте `subtract_time`, яка повертає різницю між двома об'єктами `Time` у секундах.
    Вважайте, що обидва моменти належать до тієї самої доби.
    """)


@app.function
def subtract_time(first: Time, second: Time) -> int | None:
    """Поверніть різницю між двома часами в секундах."""
    return None


@app.cell
def _():
    subtract_time(make_time(3, 2, 1), make_time(3, 2, 0))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: порівняння часу

    Реалізуйте `is_time_after`, яка повертає `True`, якщо перший час пізніший за другий у межах доби.
    Якщо моменти однакові, результат має бути `False`.
    """)


@app.function
def is_time_after(first: Time, second: Time) -> bool | None:
    """Перевірте, чи перший час пізніший за другий."""
    return None


@app.cell
def _():
    is_time_after(make_time(11, 12, 0), make_time(9, 40, 0))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: дати

    Створіть клас `Date` з атрибутами року, місяця й дня.
    Реалізуйте `make_date`, `print_date` та `is_date_after`, не використовуючи ще не вивчені засоби класів.
    """)


@app.class_definition
class Date:
    """Represents a calendar date."""


@app.function
def make_date(year: int, month: int, day: int) -> Date | None:
    """Створіть об'єкт дати з року, місяця й дня."""
    return None


@app.function
def print_date(date: Date) -> None:
    """Виведіть дату у зрозумілому форматі."""
    pass


@app.function
def is_date_after(first: Date, second: Date) -> bool | None:
    """Перевірте, чи перша дата пізніша за другу."""
    return None


@app.cell
def _():
    first_birthday = make_date(1933, 6, 22)
    second_birthday = make_date(1933, 9, 17)
    first_birthday, second_birthday


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap14.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_13.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_15.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
