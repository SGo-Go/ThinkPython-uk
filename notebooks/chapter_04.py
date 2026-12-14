# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
"""Ukrainian translation of Think Python, Chapter 4, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import math
    from dataclasses import dataclass, field

    import marimo as mo

    @dataclass
    class TurtleState:
        x: float = 0
        y: float = 0
        heading: float = 0
        width: int = 600
        height: int = 400
        pen_down: bool = True
        segments: list[tuple[float, float, float, float]] = field(default_factory=list)

    turtle_state = TurtleState()

    def make_turtle(width: int = 600, height: int = 400, delay: float = 0, auto_render: bool = True) -> None:
        """Починає нове малювання на полотні заданого розміру."""
        del delay, auto_render
        turtle_state.x = 0
        turtle_state.y = 0
        turtle_state.heading = 0
        turtle_state.width = width
        turtle_state.height = height
        turtle_state.pen_down = True
        turtle_state.segments = []

    def forward(distance: float) -> None:
        """Рухається вперед і, якщо перо опущене, малює відрізок."""
        start_x, start_y = turtle_state.x, turtle_state.y
        radians = math.radians(turtle_state.heading)
        turtle_state.x += distance * math.cos(radians)
        turtle_state.y += distance * math.sin(radians)
        if turtle_state.pen_down:
            turtle_state.segments.append((start_x, start_y, turtle_state.x, turtle_state.y))

    def left(angle: float) -> None:
        """Повертає черепашку ліворуч на заданий кут у градусах."""
        turtle_state.heading += angle

    def right(angle: float) -> None:
        """Повертає черепашку праворуч на заданий кут у градусах."""
        turtle_state.heading -= angle

    def penup() -> None:
        """Піднімає перо, щоб рух не залишав сліду."""
        turtle_state.pen_down = False

    def pendown() -> None:
        """Опускає перо, щоб рух малював лінію."""
        turtle_state.pen_down = True

    def render() -> mo.Html:
        """Повертає поточний малюнок у форматі SVG."""
        half_width, half_height = turtle_state.width / 2, turtle_state.height / 2
        lines = "".join(
            f'<line x1="{x1 + half_width:.2f}" y1="{half_height - y1:.2f}" '
            f'x2="{x2 + half_width:.2f}" y2="{half_height - y2:.2f}" '
            'stroke="#176b87" stroke-width="2" stroke-linecap="round" />'
            for x1, y1, x2, y2 in turtle_state.segments
        )
        return mo.Html(
            f'<svg viewBox="0 0 {turtle_state.width} {turtle_state.height}" '
            f'width="100%" style="max-height:420px;background:#f7fafb;border:1px solid #cbd5e1">{lines}</svg>'
        )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_03.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_05.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Функції та інтерфейси

    У цьому розділі розглянемо модуль `jupyturtle`, за допомогою якого можна створювати прості малюнки, даючи вказівки уявній черепашці.
    Ми напишемо функції для малювання квадратів, багатокутників і кіл, а також розглянемо **проєктування інтерфейсів** — спосіб створювати функції, які злагоджено працюють разом.

    У цьому зошиті черепашку малює сумісна реалізація на SVG; її команди й навчальні приклади відповідають `jupyturtle`.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Модуль jupyturtle

    Щоб користуватися модулем `jupyturtle`, його потрібно імпортувати.
    """)


@app.cell
def _():
    make_turtle()
    forward(100)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `make_turtle` створює **полотно** — ділянку екрана для малювання — і черепашку, яку зображають кругла мушля та трикутна голова.
    Круг показує її положення, а трикутник — напрямок руху.

    `forward` пересуває черепашку вперед на задану відстань і малює відрізок.
    Відстань вимірюється умовними одиницями, тож її фактичний розмір залежить від екрана.

    Ми багато разів використовуватимемо функції з `jupyturtle`.
    Щоб не писати назву модуля щоразу, можна імпортувати потрібні функції окремо.
    """)


@app.cell
def _():
    make_turtle()
    forward(100)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер імпортуймо ще дві потрібні функції — `left` і `right`.
    """)


@app.cell
def _():
    make_turtle()
    forward(50)
    left(90)
    forward(50)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ця програма пересуває черепашку на схід, а потім на північ, залишаючи два відрізки. Перш ніж продовжити, спробуйте змінити попередню програму так, щоб вона намалювала квадрат.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Малюємо квадрат

    Ось один зі способів намалювати квадрат.
    """)


@app.cell
def _():
    make_turtle()
    forward(50)
    left(90)
    forward(50)
    left(90)
    forward(50)
    left(90)
    forward(50)
    left(90)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оскільки в цій програмі одна й та сама пара рядків повторюється чотири рази, те саме можна записати коротше циклом `for`.
    """)


@app.cell
def _():
    make_turtle()
    for _ in range(4):
        forward(50)
        left(90)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Інкапсуляція та узагальнення

    Візьмімо код малювання квадрата з попереднього розділу й помістімо його у функцію `square`.
    """)


@app.function
def square() -> None:
    for _ in range(4):
        forward(50)
        left(90)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер можна викликати функцію так:
    """)


@app.cell
def _():
    make_turtle()
    square()
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перетворення фрагмента коду на функцію називається **інкапсуляцією**.
    Одна з її переваг — функція дає коду назву, яка слугує коротким поясненням.
    Інша перевага: повторний виклик функції коротший за копіювання її тіла.

    У цій версії довжина сторони квадрата завжди дорівнює `50`.
    Щоб малювати квадрати різних розмірів, передаватимемо довжину сторони як параметр.
    """)


@app.function
def square_with_length(length: float) -> None:
    for _ in range(4):
        forward(length)
        left(90)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер можна малювати квадрати різного розміру.
    """)


@app.cell
def _():
    make_turtle()
    square_with_length(30)
    square_with_length(60)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Додавання параметра називається **узагальненням**, бо функція стає придатною для ширшого кола задач.
    Попередня версія малювала квадрат лише одного розміру, а тепер можна вказати будь-яку довжину сторони.

    Додавши ще один параметр, можна зробити функцію ще загальнішою.
    Наступна функція малює правильний багатокутник із заданою кількістю сторін.
    """)


@app.function
def polygon_basic(n: int, length: float) -> None:
    angle = 360 / n
    for _ in range(n):
        forward(length)
        left(angle)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У правильного багатокутника з `n` сторонами кут повороту між сусідніми сторонами дорівнює `360 / n` градусів. Наступний приклад малює семикутник зі стороною завдовжки `30`.
    """)


@app.cell
def _():
    make_turtle()
    polygon(7, 30)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Коли функція має кілька числових аргументів, легко забути, що вони означають і в якому порядку їх передавати. Можна вказати назви параметрів безпосередньо у виклику.
    """)


@app.cell
def _():
    make_turtle()
    polygon(n=7, length=30)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Такі аргументи називають **іменованими аргументами**, але в Python частіше кажуть **іменовані параметри виклику** або **keyword arguments**.
    Не плутайте їх із ключовими словами Python, наприклад `for` і `def`.

    Оператор присвоєння `=` нагадує, як пов'язані аргументи й параметри: під час виклику функції аргументи присвоюються параметрам.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Наближене малювання кола

    Коло можна наближено намалювати багатокутником із великою кількістю коротких сторін, які важко розрізнити.
    Наступна функція використовує `polygon` для малювання 30-кутника, який наближує коло.
    """)


@app.function
def circle_polygon(radius: float) -> None:
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    polygon_basic(n, length)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `circle` приймає радіус кола.
    Вона обчислює `circumference` — довжину кола заданого радіуса.
    `n` — кількість сторін, тому `circumference / n` — довжина кожної сторони.

    Малювання може тривати довго.
    Щоб пришвидшити його, модуль `jupyturtle` дозволяє задати іменований аргумент `delay` у `make_turtle`: це час у секундах між кроками.
    Типове значення — `0.2` секунди; значення `0.02` пришвидшує малювання приблизно вдесятеро.
    """)


@app.cell
def _():
    make_turtle()
    circle_polygon(30)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Обмеження цього розв'язку в тому, що `n` — стала величина. Для дуже великих кіл сторони будуть задовгими, а для малих ми витрачатимемо час на надто короткі відрізки. Можна узагальнити функцію, додавши `n` як параметр, але поки залишмо її простою.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Рефакторинг

    Тепер напишімо загальнішу версію `circle` — функцію `arc`, яка приймає другий параметр `angle` і малює дугу заданого кута.
    Кут `360` градусів утворює повне коло, а `180` градусів — півколо.

    Для функції `circle` ми повторно використали `polygon`, бо багатокутник із багатьма сторонами добре наближує коло.
    Але функцію `arc` не можна побудувати за допомогою `polygon`.
    Замість цього створімо загальнішу версію `polygon` під назвою `polyline`.
    """)


@app.function
def polyline(n: int, length: float, angle: float) -> None:
    for _ in range(n):
        forward(length)
        left(angle)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `polyline` приймає кількість відрізків `n`, довжину відрізків `length` і кут між ними `angle`. Тепер перепишімо `polygon`, щоб він використовував `polyline`.
    """)


@app.function
def polygon(n: int, length: float) -> None:
    angle = 360.0 / n
    polyline(n, length, angle)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А `polyline` допоможе написати функцію `arc`.
    """)


@app.function
def arc(radius: float, angle: float) -> None:
    arc_length = 2 * math.pi * radius * angle / 360
    n = 30
    length = arc_length / n
    step_angle = angle / n
    polyline(n, length, step_angle)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `arc` подібна до `circle`, але обчислює `arc_length` — частину довжини кола.
    """)


@app.function
def circle_via_arc(radius: float) -> None:
    arc(radius, 360)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Нарешті, перевірмо ці функції, намалювавши щось схоже на равлика. За `delay=0` черепашка рухається якнайшвидше.
    """)


@app.cell
def _():
    make_turtle()
    polygon(n=20, length=9)
    arc(radius=70, angle=70)
    circle_via_arc(radius=10)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У цьому прикладі ми почали з робочого коду й реорганізували його, розподіливши між функціями.
    Такі зміни, що поліпшують код, не змінюючи його поведінки, називають **рефакторингом**.

    Якби ми все спланували заздалегідь, то могли б спочатку написати `polyline` й уникнути рефакторингу.
    Але часто на початку проєкту ще недостатньо відомо, щоб спроєктувати всі функції.
    Під час програмування ми краще розуміємо задачу, тож іноді рефакторинг свідчить про те, що ми чогось навчилися.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Стек викликів

    Коли викликаємо `circle`, вона викликає `arc`, а та — `polyline`.
    Послідовність викликів і параметри функцій можна показати діаграмою стека:

    | Кадр стека | Параметри |
    | ---------- | --------- |
    | `circle` | `radius = 30` |
    | `arc` | `radius = 30`, `angle = 360` |
    | `polyline` | `n = 60`, `length ≈ 3.04`, `angle ≈ 5.8` |
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Зверніть увагу: значення `angle` у `polyline` відрізняється від значення `angle` у `arc`.
    Параметри локальні: однакові назви параметрів у різних функціях позначають різні змінні, які можуть мати різні значення.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## План розробки

    **План розробки** — це процес написання програм.
    У цьому розділі ми застосовували «інкапсуляцію та узагальнення»:

    1. Спочатку напишіть невелику програму без визначень функцій.
    2. Коли програма запрацює, знайдіть у ній логічно цілісний фрагмент, помістіть його у функцію та дайте їй назву.
    3. Узагальніть функцію, додавши доречні параметри.
    4. Повторюйте кроки 1–3, доки не отримаєте набір робочих функцій.
    5. Шукайте можливості поліпшити програму рефакторингом.
       Наприклад, якщо схожий код є в кількох місцях, об'єднайте його у відповідну загальну функцію.

    Цей підхід має недоліки, до яких ми повернемося пізніше, але він корисний, коли заздалегідь незрозуміло, як поділити програму на функції.
    Він дозволяє проєктувати програму поступово.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Проєктування функції має дві частини:

    - **Інтерфейс** — спосіб використання функції: її назва, параметри й опис призначення.
    - **Реалізація** — спосіб, у який функція виконує свою роботу.

    Ось перша версія `circle`, яка використовувала `polygon`.
    """)


@app.function
def circle_interface_before(radius: float) -> None:
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    polygon(n, length)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А ось переписана версія, яка використовує `arc`.
    """)


@app.function
def circle_interface_after(radius: float) -> None:
    arc(radius, 360)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ці дві функції мають однаковий інтерфейс: вони приймають однакові параметри й виконують ту саму дію, але мають різні реалізації.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Рядки документації

    **Рядок документації** (*docstring*) — це рядок на початку функції, який пояснює її інтерфейс (`doc` — скорочення від *documentation*, документація).
    Ось приклад:
    """)


@app.function
def polyline_documented(n: int, length: float, angle: float) -> None:
    """Малює відрізки заданої довжини з указаним кутом між ними.

    n: ціла кількість відрізків
    length: довжина відрізків
    angle: кут між відрізками у градусах
    """
    for _ in range(n):
        forward(length)
        left(angle)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    За домовленістю рядки документації записують у потрійних лапках.
    Їх також називають **багаторядковими рядками**, бо потрійні лапки дозволяють переносити текст на кілька рядків.

    Рядок документації має:

    - стисло пояснювати, що робить функція, не заглиблюючись у подробиці реалізації;
    - пояснювати вплив кожного параметра на поведінку функції;
    - зазначати тип кожного параметра, якщо він не очевидний.

    Така документація — важлива частина проєктування інтерфейсу.
    Добре спроєктований інтерфейс легко пояснити; якщо функцію важко описати, можливо, її інтерфейс варто поліпшити.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Інтерфейс — це своєрідна угода між функцією та її викликачем.
    Викликач погоджується надати певні аргументи, а функція — виконати певну роботу.

    Наприклад, `polyline` потребує три аргументи: `n` має бути цілим числом, `length` — додатним числом, а `angle` — числом, заданим у градусах.

    Такі вимоги називають **передумовами**: вони мають бути істинними до початку роботи функції.
    Умови наприкінці роботи називають **післяумовами**.
    Післяумови описують запланований ефект функції, наприклад малювання відрізків, і побічні ефекти, як-от переміщення черепашки.

    За передумови відповідає викликач.
    Якщо він порушив передумову й функція працює неправильно, помилка у викликачі, а не у функції.

    Якщо передумови виконано, але післяумови не виконано, помилка у функції.
    Чіткі передумови й післяумови допомагають налагоджувати програму.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **проєктування інтерфейсу:** процес визначення інтерфейсу функції, зокрема параметрів, які вона має приймати;

    **полотно:** вікно для показу графічних елементів, зокрема ліній, кіл, прямокутників та інших фігур;

    **інкапсуляція:** перетворення послідовності інструкцій на визначення функції;

    **узагальнення:** заміна надмірно конкретного елемента, наприклад числа, на доречніший загальний елемент, наприклад змінну чи параметр;

    **іменований аргумент:** аргумент, у якому вказано назву параметра;

    **рефакторинг:** зміна робочої програми для поліпшення інтерфейсів функцій та інших властивостей коду;

    **план розробки:** процес написання програм;

    **рядок документації:** рядок на початку визначення функції, який описує її інтерфейс;

    **багаторядковий рядок:** рядок у потрійних лапках, який може займати кілька рядків програми;

    **передумова:** вимога, яку викликач має виконати до початку роботи функції;

    **післяумова:** вимога, яку функція має виконати до завершення роботи.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    Якщо комірка Marimo завершується помилкою, повний traceback з'являється автоматично.
    Виконуйте вправи в комірках коду.

    Для вправ нижче можуть знадобитися ще дві функції черепашки:

    - `penup` підіймає уявне перо, щоб під час руху не залишався слід;
    - `pendown` знову опускає перо.

    Наступна функція використовує їх, щоб пересунути черепашку без сліду.
    """)


@app.function
def jump(length: float) -> None:
    """Рухається вперед на length одиниць, не залишаючи сліду.

    Після виконання перо опущене.
    """
    penup()
    forward(length)
    pendown()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть функцію `rectangle`, яка малює прямокутник із заданими довжинами сторін.
    Наприклад, можна намалювати прямокутник завширшки `80` і заввишки `40`.
    """)


@app.function
def rectangle_basic(width: float, height: float) -> None:
    """Намалюйте прямокутник із заданими шириною та висотою."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функцію:
    """)


@app.cell
def _():
    make_turtle()
    rectangle(80, 40)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть функцію `rhombus`, яка малює ромб із заданою довжиною сторони й внутрішнім кутом.
    Наприклад, можна намалювати ромб зі стороною `50` і кутом `60` градусів.
    """)


@app.function
def rhombus_basic(length: float, angle: float) -> None:
    """Намалюйте ромб із заданою стороною та внутрішнім кутом."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функцію:
    """)


@app.cell
def _():
    make_turtle()
    rhombus(50, 60)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть загальнішу функцію `parallelogram`, яка малює паралелограм.
    Потім перепишіть `rectangle` і `rhombus`, щоб вони використовували `parallelogram`.
    """)


@app.function
def parallelogram(length: float, side: float, angle: float) -> None:
    """Намалюйте паралелограм із заданими сторонами та кутом."""
    pass


@app.function
def rectangle(width: float, height: float) -> None:
    """Намалюйте прямокутник за допомогою паралелограма."""
    pass


@app.function
def rhombus(length: float, angle: float) -> None:
    """Намалюйте ромб за допомогою паралелограма."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функції:
    """)


@app.cell
def _():
    make_turtle(width=400)
    jump(-120)
    rectangle(80, 40)
    jump(100)
    rhombus(50, 60)
    jump(80)
    parallelogram(80, 50, 60)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть достатньо загальні функції, щоб малювати такі фігури.

    ![Сектори для складання фігури](https://github.com/AllenDowney/ThinkPython/raw/v3/jupyturtle_pie.png)

    Підказка: напишіть `triangle`, яка малює один трикутний сектор, а потім `draw_pie`, яка використовує `triangle`.
    """)


@app.function
def triangle(length: float, angle: float) -> None:
    """Намалюйте трикутний сектор заданого розміру."""
    pass


@app.function
def draw_pie(slices: int, length: float) -> None:
    """Намалюйте pie-фігуру з заданої кількості секторів."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функції:
    """)


@app.cell
def _():
    make_turtle()
    jump(-80)
    size = 40
    draw_pie(5, size)
    jump(2 * size)
    draw_pie(6, size)
    jump(2 * size)
    draw_pie(7, size)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть достатньо загальні функції, щоб малювати квіти, подібні до цих.

    ![Квітка, намальована черепашкою](https://github.com/AllenDowney/ThinkPython/raw/v3/jupyturtle_flower.png)

    Підказка: використайте `arc`, щоб написати `petal` — функцію для малювання однієї пелюстки.
    """)


@app.function
def petal(radius: float, angle: float) -> None:
    """Намалюйте одну пелюстку з дуг заданого радіуса й кута."""
    pass


@app.function
def flower(petals: int, radius: float, angle: float) -> None:
    """Намалюйте квітку із заданою кількістю пелюсток."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функції.
    Оскільки малюнок складається з багатьох коротких відрізків, він може з'являтися повільно.
    У `jupyturtle` аргумент `auto_render=False` вимикає оновлення після кожного кроку; наприкінці викличте `render`.
    Під час налагодження можна прибрати `auto_render=False`.
    """)


@app.cell
def _():
    make_turtle()
    jump(-60)
    flower(7, 60, 60)
    jump(120)
    flower(9, 40, 85)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Запитайте віртуального помічника

    У Python є кілька модулів на зразок `jupyturtle`, а використаний у цьому розділі налаштовано спеціально для книжки.
    Тому віртуальний помічник може не знати, який модуль застосувати.
    Якщо надати кілька прикладів, він, імовірно, розбереться.
    Спробуйте цей запит і попросіть написати функцію для малювання спіралі:

    ```python
    from jupyturtle import make_turtle, forward, left
    import math

    def polygon(n, length):
        angle = 360 / n
        for i in range(n):
            forward(length)
            left(angle)

    def circle(radius):
        circumference = 2 * math.pi * radius
        n = 30
        length = circumference / n
        polygon(n, length)

    make_turtle(delay=0)
    circle(30)
    ```

    Напишіть функцію, яка малює спіраль.

    Пам'ятайте: результат може використовувати ще не вивчені можливості й містити помилки.
    Скопіюйте код від помічника й перевірте, чи вдасться його запустити.
    Якщо відповідь не допомогла, змініть запит.
    """)


@app.cell
def _():
    # Вставте сюди розв'язання.
    print("Напишіть тут функцію для малювання спіралі.")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap04.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_03.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_05.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
