# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
"""Ukrainian translation of Think Python, Chapter 15, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_14.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_16.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Класи й методи

    У попередньому розділі ми створили клас `Time` і окремі функції для роботи з його об'єктами.
    Тепер перенесемо поведінку всередину класу й розглянемо спеціальні методи Python.
    """)


@app.class_definition
class Time:
    """Represents a time of day."""

    def __init__(self, hour: int = 0, minute: int = 0, second: int = 0) -> None:
        """Initialize the time components."""
        self.hour = hour
        self.minute = minute
        self.second = second

    def time_to_int(self) -> int:
        """Convert the time to seconds since midnight."""
        return (self.hour * 60 + self.minute) * 60 + self.second

    @staticmethod
    def int_to_time(seconds: int) -> Time:
        """Convert seconds since midnight to a time object."""
        seconds %= 24 * 60 * 60
        minutes, second = divmod(seconds, 60)
        hour, minute = divmod(minutes, 60)
        return Time(hour, minute, second)

    def add_time(self, hours: int, minutes: int, seconds: int) -> Time:
        """Return a new time after adding a duration."""
        duration = Time(hours, minutes, seconds)
        return Time.int_to_time(self.time_to_int() + duration.time_to_int())

    def is_after(self, other: Time) -> bool:
        """Check whether this time follows another time."""
        assert self.is_valid(), "self is not a valid Time"
        assert other.is_valid(), "other is not a valid Time"
        return self.time_to_int() > other.time_to_int()

    def is_valid(self) -> bool:
        """Check the time invariants."""
        return (
            isinstance(self.hour, int)
            and isinstance(self.minute, int)
            and self.hour >= 0
            and 0 <= self.minute < 60
            and 0 <= self.second < 60
        )

    def print_time(self) -> None:
        """Print the formatted time."""
        print(self)

    def __str__(self) -> str:
        """Return a zero-padded representation of the time."""
        return f"{self.hour:02d}:{self.minute:02d}:{self.second:02d}"

    def __add__(self, other: Time) -> Time:
        """Add two times and return a normalized result."""
        return Time.int_to_time(self.time_to_int() + other.time_to_int())


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Визначення методів

    Метод — це функція, визначена всередині класу.
    Під час виклику `object.method(...)` Python передає об'єкт як перший аргумент `self`.
    """)


@app.cell
def _():
    start_time = Time(9, 40, 0)
    start_time.print_time()
    return (start_time,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод можна викликати через клас, передавши екземпляр явно, або через екземпляр, який автоматично стає `self`.
    """)


@app.cell
def _(start_time):
    Time.time_to_int(start_time), start_time.time_to_int()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Ще один метод

    Перетворення часу на секунди можна визначити як метод екземпляра.
    Перетворення у зворотному напрямку не потребує вже наявного часу, тому підійде статичний метод.
    """)


@app.cell
def _():
    Time.int_to_time(34_800)


@app.cell
def _(start_time):
    duration_time = Time(1, 32, 0)
    end_time = start_time.add_time(1, 32, 0)
    end_time
    return duration_time, end_time


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `is_after` порівнює часи, викликаючи метод перетворення на секунди:
    """)


@app.cell
def _(end_time, start_time):
    end_time.is_after(start_time)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Метод `__str__`

    Спеціальний метод `__str__` визначає текстове представлення об'єкта.
    Python викликає його, коли потрібен `str(object)` або друк через `print`.
    """)


@app.cell
def _(end_time):
    str(end_time), repr(end_time)


@app.cell
def _(end_time):
    print(end_time)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Метод `__init__`

    Метод `__init__` автоматично викликається після створення екземпляра.
    Він установлює атрибути; типові значення дають змогу пропускати частину аргументів.
    """)


@app.cell
def _():
    default_time = Time()
    hour_only_time = Time(9)
    hour_minute_time = Time(9, 45)
    default_time, hour_only_time, hour_minute_time


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Перевантаження операторів

    Спеціальний метод `__add__` визначає поведінку оператора `+` для власного типу.
    Він повертає новий об'єкт, не змінюючи початкові значення.
    """)


@app.cell
def _(duration_time, start_time):
    start_time + duration_time


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження та інваріанти

    **Інваріант** — умова, яка має залишатися істинною для коректного об'єкта.
    Для часу години невід'ємні, хвилини й секунди належать діапазону від `0` до `59`, а години та хвилини є цілими числами.
    """)


@app.cell
def _():
    invalid_duration = Time(minute=132)
    invalid_duration.is_valid()
    return (invalid_duration,)


@app.cell
def _(invalid_duration, start_time):
    start_time.is_after(invalid_duration)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **метод:** функція, визначена в класі та викликана для екземпляра;

    **одержувач:** об'єкт, для якого викликають метод;

    **статичний метод:** метод, який можна викликати без екземпляра-одержувача;

    **спеціальний метод:** метод, що змінює поведінку операторів або вбудованих функцій;

    **перевантаження оператора:** визначення дій оператора для власного типу;

    **інваріант:** умова, яка має залишатися істинною.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    Порівняйте методи екземпляра зі статичними методами та попросіть перетворити звичайну функцію на метод.
    За бажанням дізнайтеся, як декоратор `@staticmethod` позначає статичний метод.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: клас `Date`

    Створіть клас дати з атрибутами року, місяця та дня.
    Реалізуйте `__init__`, `__str__` і `is_after`, використовуючи метод `to_tuple` для порівняння дат у порядку рік–місяць–день.
    Перевірте дати 22 червня та 17 вересня 1933 року.
    """)


@app.cell
def _():
    class Date:
        """Represents a calendar date."""

        pass

    date_exercise_stub = Date
    date_exercise_stub


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap15.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_14.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_16.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
