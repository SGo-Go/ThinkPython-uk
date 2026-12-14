# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
"""Ukrainian translation of Think Python, Chapter 16, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    from copy import copy, deepcopy

    import marimo as mo


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_15.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_17.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Класи й об'єкти

    Класи дають змогу моделювати геометричні поняття та їхні зв'язки.
    Почнемо з точки на площині, потім створимо лінії та прямокутники, що містять інші об'єкти.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Створення точки

    Точка має дві координати.
    Їх можна зберігати окремо або в послідовності, але власний тип об'єднує пов'язані дані та поведінку.
    """)


@app.class_definition
class Point:
    """Represents a point in two-dimensional space."""

    def __init__(self, x: float, y: float) -> None:
        """Initialize the point coordinates."""
        self.x = x
        self.y = y

    def __str__(self) -> str:
        """Return a readable point representation."""
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other: object) -> bool:
        """Compare point coordinates."""
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y

    def translate(self, dx: float, dy: float) -> None:
        """Move this point in place."""
        self.x += dx
        self.y += dy

    def translated(self, dx: float = 0, dy: float = 0) -> Point:
        """Return a moved copy of this point."""
        return Point(self.x + dx, self.y + dy)


@app.cell
def _():
    start_point = Point(0, 0)
    str(start_point)
    return (start_point,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `translate` змінює наявний об'єкт, а `translated` створює нову точку.
    """)


@app.cell
def _(start_point):
    moved_point = copy(start_point)
    moved_point.translate(300, 0)
    independently_moved_point = start_point.translated(0, 150)
    str(moved_point), str(independently_moved_point), str(start_point)
    return (independently_moved_point,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Створення лінії

    Лінія містить посилання на дві точки.
    Метод `draw` повертає їхні координати для візуалізації або подальшої обробки.
    """)


@app.class_definition
class Line:
    """Represents a line segment between two points."""

    def __init__(self, p1: Point, p2: Point) -> None:
        """Initialize the endpoints."""
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        """Return a readable line representation."""
        return f"Line({self.p1}, {self.p2})"

    def draw(self) -> tuple[Point, Point]:
        """Return endpoint data for drawing this line."""
        return self.p1, self.p2

    def __eq__(self, other: object) -> bool:
        """Compare endpoints without regard to their order."""
        return NotImplemented

    def midpoint(self) -> Point | None:
        """Return the midpoint of the line segment."""
        return None


@app.cell
def _(independently_moved_point, start_point):
    first_line = Line(start_point, independently_moved_point)
    str(first_line), first_line.draw()
    return (first_line,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Рівність та ідентичність

    Два об'єкти можуть мати однакові значення, але бути різними об'єктами.
    Оператор `==` перевіряє рівність за визначеним `__eq__`, а `is` — чи є це те саме посилання.
    """)


@app.cell
def _():
    first_equal_point = Point(200, 100)
    second_equal_point = Point(200, 100)
    first_equal_point == second_equal_point, first_equal_point is second_equal_point


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Створення прямокутника

    Для прямокутника з горизонтальними й вертикальними сторонами достатньо ширини, висоти та однієї кутової точки.
    Кути й ребра можна обчислити з цих трьох значень.
    """)


@app.class_definition
class Rectangle:
    """Represents an axis-aligned rectangle."""

    def __init__(self, width: float, height: float, corner: Point) -> None:
        """Initialize rectangle dimensions and lower-left corner."""
        self.width = width
        self.height = height
        self.corner = corner

    def __str__(self) -> str:
        """Return a readable rectangle representation."""
        return f"Rectangle({self.width}, {self.height}, {self.corner})"

    def make_points(self) -> tuple[Point, Point, Point, Point]:
        """Return the rectangle's corners in order."""
        first = self.corner
        second = first.translated(self.width, 0)
        third = second.translated(0, self.height)
        fourth = third.translated(-self.width, 0)
        return first, second, third, fourth

    def make_lines(self) -> tuple[Line, Line, Line, Line]:
        """Return the four edges of the rectangle."""
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)

    def draw(self) -> tuple[Line, Line, Line, Line]:
        """Return edge data for drawing this rectangle."""
        return self.make_lines()

    def grow(self, dwidth: float, dheight: float) -> None:
        """Change the rectangle dimensions in place."""
        self.width += dwidth
        self.height += dheight

    def translate(self, dx: float, dy: float) -> None:
        """Move the rectangle by changing its corner point."""
        self.corner.translate(dx, dy)

    def midpoint(self) -> Point | None:
        """Return the center of the rectangle."""
        return None

    def make_cross(self) -> list[Line] | None:
        """Return two lines connecting opposite edge midpoints."""
        return None


@app.cell
def _():
    rectangle_corner = Point(30, 20)
    first_rectangle = Rectangle(100, 50, rectangle_corner)
    first_rectangle, first_rectangle.make_points(), first_rectangle.make_lines()
    return (first_rectangle,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `grow` змінює ширину й висоту. Після `copy` два прямокутники різні, але їхній вкладений кут може залишатися спільним.
    """)


@app.cell
def _(first_rectangle):
    grown_rectangle = copy(first_rectangle)
    grown_rectangle.grow(60, 40)
    grown_rectangle is first_rectangle, grown_rectangle.corner is first_rectangle.corner
    return (grown_rectangle,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Переміщення копії змінює спільний кут, тому початковий прямокутник теж пересувається. Це побічний ефект поверхневого копіювання.
    """)


@app.cell
def _(first_rectangle, grown_rectangle):
    grown_rectangle.translate(30, 20)
    str(first_rectangle), str(grown_rectangle)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `deepcopy` копіює вкладені об'єкти. Після нього прямокутники та їхні кути не ділять одне посилання.
    """)


@app.cell
def _():
    deep_copy_source = Rectangle(100, 50, Point(20, 20))
    independent_rectangle = deepcopy(deep_copy_source)
    copied_corner_is_shared = deep_copy_source.corner is independent_rectangle.corner
    copied_corner_is_shared
    return deep_copy_source, independent_rectangle


@app.cell
def _(deep_copy_source, independent_rectangle):
    deep_copy_source.translate(50, 30)
    independent_rectangle.grow(100, 60)
    str(deep_copy_source), str(independent_rectangle)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Поліморфізм

    Різні класи можуть реалізувати метод з однаковою назвою.
    Тоді цикл може викликати `draw` для кожного об'єкта, не перевіряючи його точний тип.
    """)


@app.cell
def _(first_line, first_rectangle):
    shapes = [first_line, first_rectangle]
    shape_drawings = [shape.draw() for shape in shapes]
    shape_drawings


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `translated` також демонструє чистий підхід: вона обчислює нові координати й не змінює точку-аргумент.
    """)


@app.cell
def _(start_point):
    translated_point = Point(start_point.x + 10, start_point.y + 15)
    translated_point, start_point


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **поверхнева копія:** копіює зовнішній об'єкт, але не вкладені об'єкти;

    **глибока копія:** копіює об'єкт і вкладені об'єкти;

    **поліморфізм:** можливість застосовувати однакову операцію до об'єктів різних типів.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    Перед запитом до віртуального помічника додайте до нього визначення класів `Point`, `Line` і `Rectangle`, щоб відповідь відповідала саме цим атрибутам.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: рівність ліній

    Реалізуйте `Line.__eq__`, щоб лінії були рівними, якщо їхні кінцеві точки попарно рівні в прямому або зворотному порядку.
    """)


@app.cell
def _():
    first_line_for_equality = Line(Point(0, 0), Point(200, 100))
    second_line_for_equality = Line(Point(200, 100), Point(0, 0))
    reversed_lines_are_equal = first_line_for_equality == second_line_for_equality
    reversed_lines_are_equal


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: середини

    Реалізуйте `Line.midpoint`, яка повертає середню точку відрізка, та `Rectangle.midpoint`, яка повертає центр прямокутника.
    """)


@app.cell
def _(first_line):
    first_line.midpoint()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: хрест усередині прямокутника

    Реалізуйте `Rectangle.make_cross`: обчисліть середини чотирьох сторін і поверніть дві лінії, що з'єднують протилежні середини.
    """)


@app.cell
def _(first_rectangle):
    first_rectangle.make_cross()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: коло

    Створіть клас `Circle` з центром-точкою та радіусом.
    Додайте `__init__`, `__str__` і `draw`, а потім викликайте `draw` для ліній, прямокутників і кіл одним циклом.
    """)


@app.cell
def _():
    class Circle:
        """Represents a circle."""

        pass

    circle_exercise_stub = Circle
    circle_exercise_stub


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap16.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_15.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_17.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
