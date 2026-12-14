# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
"""Ukrainian translation of Think Python, Chapter 5, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import math
    import time
    from dataclasses import dataclass, field

    import marimo as mo

    @dataclass
    class TurtleState:
        """Зберігає стан черепашки та намальовані відрізки."""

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
        """Рухається вперед і, якщо перо опущене, малює відрізок."""  # noqa: RUF002
        start_x, start_y = turtle_state.x, turtle_state.y
        radians = math.radians(turtle_state.heading)
        turtle_state.x += distance * math.cos(radians)
        turtle_state.y += distance * math.sin(radians)
        if turtle_state.pen_down:
            turtle_state.segments.append((start_x, start_y, turtle_state.x, turtle_state.y))

    def back(distance: float) -> None:
        """Рухається назад на задану відстань."""
        forward(-distance)

    def left(angle: float) -> None:
        """Повертає черепашку ліворуч на заданий кут у градусах."""  # noqa: RUF002
        turtle_state.heading += angle

    def right(angle: float) -> None:
        """Повертає черепашку праворуч на заданий кут у градусах."""  # noqa: RUF002
        turtle_state.heading -= angle

    def penup() -> None:
        """Піднімає перо, щоб рух не залишав сліду."""  # noqa: RUF002
        turtle_state.pen_down = False

    def pendown() -> None:
        """Опускає перо, щоб рух малював лінію."""  # noqa: RUF002
        turtle_state.pen_down = True

    def render() -> mo.Html:
        """Повертає поточний малюнок у форматі SVG."""  # noqa: RUF002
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

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_04.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_06.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Умовні конструкції та рекурсія

    Головна тема цього розділу — інструкція `if`, яка виконує різний код залежно від стану програми.
    За допомогою `if` ми розглянемо одну з найпотужніших ідей програмування — **рекурсію**.

    Спочатку познайомимося з трьома новими можливостями: оператором остачі від ділення, булевими виразами та логічними операторами.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Цілочисельне ділення й остача

    Згадайте: оператор цілочисельного ділення `//` ділить два числа й округлює результат униз до цілого.
    Наприклад, нехай фільм триває 105 хвилин.
    Скільки це годин?
    Звичайне ділення повертає число з рухомою комою:
    """)


@app.cell
def _():
    movie_minutes = 105
    movie_minutes / 60
    return (movie_minutes,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Години зазвичай не записують десятковим дробом. Цілочисельне ділення дає кількість повних годин, округлюючи результат униз:
    """)


@app.cell
def _(movie_minutes):
    movie_hours = movie_minutes // 60
    movie_hours
    return (movie_hours,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб знайти решту хвилин, можна відняти кількість хвилин у повних годинах:
    """)


@app.cell
def _(movie_hours, movie_minutes):
    movie_remainder = movie_minutes - movie_hours * 60
    movie_remainder


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Або скористатися **оператором остачі від ділення** `%`, який повертає остачу:
    """)


@app.cell
def _():
    105 % 60


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор остачі корисніший, ніж здається.
    Наприклад, він дає змогу перевірити, чи ділиться одне число на інше: якщо `x % y` дорівнює нулю, `x` ділиться на `y`.

    Також можна дістати останню цифру або кілька останніх цифр числа.
    Наприклад, `x % 10` повертає останню цифру числа в десятковій системі, а `x % 100` — дві останні цифри.
    """)


@app.cell
def _():
    digit_example = 123
    digit_example % 10
    return (digit_example,)


@app.cell
def _(digit_example):
    digit_example % 100


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Нарешті, оператор остачі можна використовувати для **циклічного рахунку**.
    Наприклад, якщо подія починається об 11-й годині ранку й триває три години, оператор допоможе знайти час завершення.
    """)


@app.cell
def _():
    event_start = 11
    event_duration = 3
    event_end = (event_start + event_duration) % 12
    event_end


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Подія завершиться о 2-й годині дня.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Булеві вирази

    **Булевий вираз** — це вираз, значення якого істинне або хибне.
    Наприклад, оператор рівності `==` порівнює два значення й повертає `True`, якщо вони однакові, або `False`, якщо різні:
    """)


@app.cell
def _():
    5 == 5  # noqa: B015


@app.cell
def _():
    5 == 7  # noqa: B015


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Поширена помилка — використати один знак рівності (`=`) замість двох (`==`). Пам'ятайте: `=` присвоює значення змінній, а `==` порівнює два значення.
    """)


@app.cell
def _():
    x = 5
    y = 7
    return x, y


@app.cell
def _(x, y):
    x == y  # noqa: B015


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `True` і `False` — спеціальні значення типу `bool`; це не рядки:
    """)


@app.cell
def _():
    type(True)  # noqa: UP003


@app.cell
def _():
    type(False)  # noqa: UP003


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `==` — один із **операторів порівняння**. Інші оператори порівняння:
    """)


@app.cell
def _(x, y):
    x != y  # noqa: B015


@app.cell
def _(x, y):
    x > y  # noqa: B015


@app.cell
def _(x, y):
    x < y  # noqa: B015


@app.cell
def _(x, y):
    x >= y  # noqa: B015


@app.cell
def _(x, y):
    x <= y  # noqa: B015


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Логічні оператори

    Булеві значення можна поєднувати **логічними операторами**.
    Найпоширеніші — `and`, `or` і `not`; їхні значення подібні до відповідних англійських слів.
    Наприклад, вираз нижче істинний, лише якщо `x` більше за нуль **і** менше за десять.
    """)


@app.cell
def _(x):
    x > 0 and x < 10


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Наступний вираз істинний, якщо виконується хоча б одна умова: число ділиться на 2 **або** на 3.
    """)


@app.cell
def _(x):
    x % 2 == 0 or x % 3 == 0


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `not` заперечує булевий вираз. Отже, наступний вираз істинний, якщо `x > y` — хибний.
    """)


@app.cell
def _(x, y):
    not x > y


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Формально операндами логічних операторів мають бути булеві вирази, але Python не надто суворий: будь-яке ненульове число сприймається як `True`.
    """)


@app.cell
def _():
    42 and True


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Така гнучкість буває корисною, але має тонкощі, які можуть збивати з пантелику. Можливо, її краще уникати.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Інструкція if

    Щоб писати корисні програми, майже завжди потрібно перевіряти умови й відповідно змінювати поведінку програми.
    **Умовні інструкції** дають таку можливість.
    Найпростіша з них — `if`:
    """)


@app.cell
def _(x):
    if x > 0:
        print("x додатне")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `if` — ключове слово Python.
    Інструкція `if`, як і визначення функції, складається із заголовка та відступленої інструкції або послідовності інструкцій, які називають **блоком**.

    Булевий вираз після `if` називається **умовою**.
    Якщо вона істинна, виконується відступлений блок; інакше він пропускається.

    Блок може містити скільки завгодно інструкцій, але не може бути порожнім.
    Інколи потрібен блок-заповнювач для коду, який ще не написано.
    Для цього є інструкція `pass`, яка нічого не робить.
    """)


@app.cell
def _(x):
    if x < 0:
        pass  # TODO: потрібно опрацювати від'ємні значення


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Коментар `TODO` — звичне нагадування про роботу, яку ще треба виконати.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Частина else

    Інструкція `if` може мати другу частину — частину `else`.
    Її синтаксис такий:
    """)


@app.cell
def _(x):
    if x % 2 == 0:
        print("x парне")
    else:
        print("x непарне")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо умова істинна, виконується перший відступлений блок; інакше виконується другий.
    Якщо `x` парне, остача від ділення на `2` дорівнює `0`, тож програма виведе `x парне`.
    Якщо `x` непарне, остача дорівнює `1`, умова хибна й програма виведе `x непарне`.

    Умова завжди істинна або хибна, тому виконається рівно один із варіантів.
    Ці варіанти називаються **гілками**.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Ланцюжок умов

    Іноді можливих варіантів більше ніж два, отже потрібно більше ніж дві гілки.
    Один зі способів записати таке обчислення — **ланцюжок умов** із частиною `elif`.
    """)


@app.cell
def _(x, y):
    if x < y:
        print("x менше за y")
    elif x > y:
        print("x більше за y")
    else:
        print("x і y рівні")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `elif` — скорочення від *else if* («інакше, якщо»).
    Кількість частин `elif` не обмежена.
    Частина `else`, якщо вона є, має бути останньою.

    Умови перевіряються по черзі.
    Якщо перша хибна, перевіряється наступна.
    Коли одна з умов істинна, виконується відповідна гілка, а інструкція `if` завершується.
    Навіть якщо істинні кілька умов, виконається лише перша відповідна гілка.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вкладені умови

    Одну умовну інструкцію можна розмістити всередині іншої.
    Приклад із попереднього розділу можна було записати так:
    """)


@app.cell
def _(x, y):
    if x == y:
        print("x і y рівні")
    else:
        if x < y:
            print("x менше за y")
        else:
            print("x більше за y")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Зовнішня інструкція `if` має дві гілки.
    Перша містить просту інструкцію, а друга — ще одну інструкцію `if` із двома власними гілками.
    Вони також прості, хоча могли б містити інші умовні інструкції.

    Відступи показують структуру вкладених умов, але їх може бути важко читати.
    Коли можливо, краще уникати зайвого вкладення.
    Логічні оператори часто допомагають спростити такі умови.
    Ось приклад вкладених умов:
    """)


@app.cell
def _(x):
    if 0 < x:
        if x < 10:
            print("x — додатне однозначне число")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `print` виконається, лише якщо обидві умови виконано. Того самого результату можна досягти оператором `and`.
    """)


@app.cell
def _(x):
    if 0 < x and x < 10:
        print("x — додатне однозначне число")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для такої умови Python має ще коротший запис:
    """)


@app.cell
def _(x):
    if 0 < x < 10:
        print("x — додатне однозначне число")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Рекурсія

    Функція може викликати саму себе.
    Навіщо це потрібно, може бути не одразу зрозуміло, але це одна з найпотужніших можливостей програмування.
    Розгляньмо приклад.
    """)


@app.function
def countdown(n: int) -> None:
    """Виводить числа від n до нуля, а потім повідомлення про старт."""  # noqa: RUF002
    if n <= 0:
        print("Старт!")
    else:
        print(n)
        countdown(n - 1)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо `n` дорівнює нулю або менше, `countdown` виводить «Старт!». Інакше вона виводить `n`, а потім викликає себе з аргументом `n - 1`.
    """)


@app.cell
def _():
    countdown(3)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Виклик `countdown(3)` починається зі значенням `n = 3`.
    Оскільки `n > 0`, функція виводить `3` і викликає себе з `n = 2`.
    Далі аналогічно виводяться `2` і `1`.
    Виклик із `n = 0` виводить «Старт!» і завершується.
    Після цього послідовно завершуються попередні виклики.

    Функція, яка викликає саму себе, називається **рекурсивною**.
    Ще один приклад — функція, яка виводить рядок `n` разів.
    """)


@app.function
def print_n_times(text: str, count: int) -> None:
    """Виводить рядок задану кількість разів."""
    if count > 0:
        print(text)
        print_n_times(text, count - 1)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо `count` додатне, `print_n_times` виводить `text` і викликає себе зі зменшеним на одиницю значенням `count`. Якщо `count` дорівнює нулю або менше, умова хибна й функція нічого не робить. Ось приклад:
    """)


@app.cell
def _():
    print_n_times("Спам ", 4)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для таких простих прикладів цикл `for`, імовірно, був би простішим. Але далі трапляться задачі, які важко розв'язати циклом `for` і легко — рекурсією, тому корисно познайомитися з нею вже зараз.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Діаграми стека рекурсивних функцій

    Діаграма стека показує кадри, створені під час виклику `countdown(3)`:

    | Кадр | Значення `n` |
    | ---- | ------------: |
    | `countdown` | 3 |
    | `countdown` | 2 |
    | `countdown` | 1 |
    | `countdown` | 0 |

    Чотири кадри `countdown` мають різні значення параметра `n`.
    Нижній кадр, де `n = 0`, називається **базовим випадком**.
    Він не викликає функцію рекурсивно, тому нові кадри більше не створюються.

    Для `print_n_times("Hello", 2)` стек виглядає так:

    | Кадр | `text` | `count` |
    | ---- | ------ | ------: |
    | `print_n_times` | `Hello` | 2 |
    | `print_n_times` | `Hello` | 1 |
    | `print_n_times` | `Hello` | 0 |
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Нескінченна рекурсія

    Якщо рекурсія ніколи не досягає базового випадку, вона без кінця створює нові виклики й програма не завершується.
    Це називають **нескінченною рекурсією**, і зазвичай це небажано.
    Ось найпростіша така функція:
    """)


@app.function
def recurse_forever() -> None:
    """Викликає себе без базового випадку для прикладу нескінченної рекурсії."""  # noqa: RUF002
    recurse_forever()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кожен виклик `recurse_forever` викликає її знову й створює ще один кадр. Python обмежує кількість кадрів у стеку; перевищення межі спричиняє помилку часу виконання.
    """)


@app.cell
def _():
    recursion_error = ""
    try:
        recurse_forever()
    except RecursionError as error:
        recursion_error = f"{type(error).__name__}: межу рекурсії перевищено"
    mo.md(recursion_error)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо нескінченна рекурсія виникла випадково, перевірте, чи має функція базовий випадок, який не викликає її знову. Якщо такий випадок є, переконайтеся, що виконання гарантовано до нього дійде.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Введення з клавіатури

    Досі написані нами програми не отримували даних від користувача й щоразу виконували те саме.
    Вбудована функція Python `input` зупиняє програму й чекає, доки користувач щось введе.
    Після натискання *Enter* програма продовжує роботу, а `input` повертає введений текст як рядок.

    У Marimo замість блокувального `input()` використаємо текстове поле.
    """)


@app.cell
def _():
    typed_text = mo.ui.text(value="Вітаю!", label="Введіть текст")
    typed_text
    return (typed_text,)


@app.cell(hide_code=True)
def _(typed_text):
    mo.md(f"""
    Ви ввели: `{typed_text.value}`. Функція `input` повертає текст у вигляді рядка.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перш ніж отримувати введення, можна показати підказку з проханням увести певне значення. У функції `input` це робиться аргументом prompt. У Marimo текст підказки задають міткою поля:
    """)


@app.cell
def _():
    name_input = mo.ui.text(value="Марко", label="Як вас звати?")
    name_input
    return (name_input,)


@app.cell
def _(name_input):
    name_input.value


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Послідовність `\n` у prompt означає **новий рядок**, який переносить введення на наступний рядок. Якщо очікується ціле число, результат `input` можна перетворити на `int`.
    """)


@app.cell
def _():
    speed_input = mo.ui.text(value="42", label="Уведіть швидкість")
    speed_input
    return (speed_input,)


@app.cell
def _(speed_input):
    speed_input.value


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо користувач введе не ціле число, перетворення спричинить помилку часу виконання. Перевірмо це без переривання зошита:
    """)


@app.cell
def _(speed_input):
    conversion_error = ""
    try:
        int(speed_input.value)
    except ValueError as error:
        conversion_error = f"**ValueError:** `{error}`"
    mo.md(conversion_error or f"Ціле число: `{int(speed_input.value)}`")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Пізніше ми розглянемо, як обробляти такі помилки.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Повідомлення про синтаксичну помилку або помилку часу виконання містить багато відомостей, і їх може бути важко прочитати.
    Найкорисніші частини зазвичай такі:

    - тип помилки;
    - місце, де її виявлено.

    Синтаксичні помилки зазвичай легко знайти, але є підступні випадки.
    Помилки з пробілами й табуляціями складно помітити, бо ці символи невидимі й ми звикли їх ігнорувати.
    """)


@app.cell
def _():
    indentation_error = ""
    try:
        compile("x = 5\n y = 6", "<приклад>", "exec")
    except IndentationError as error:
        indentation_error = f"**IndentationError:** рядок {error.lineno}: `{error.msg}`"
    mo.md(indentation_error)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У цьому прикладі перед другим рядком є зайвий пробіл. Повідомлення вказує на `y`, але це може вводити в оману: воно показує, де проблему виявили, а не обов'язково де її створили.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Те саме буває з помилками часу виконання. Наприклад, спробуймо перевести відношення у децибели:
    """)


@app.cell
def _():
    ratio_error = ""
    try:
        numerator = 9
        denominator = 10
        ratio = numerator // denominator
        _ = 10 * math.log10(ratio)
    except ValueError as error:
        ratio_error = f"**ValueError:** `{error}` (ratio дорівнює нулю)"
    mo.md(ratio_error)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Помилка з'являється під час обчислення логарифма, але проблема виникла раніше: у четвертому рядку використано цілочисельне ділення замість ділення з рухомою комою, тому `ratio` дорівнює нулю. `math.log10(0)` спричиняє `ValueError`, бо логарифм нуля не визначений.

    Уважно читайте повідомлення про помилки, але не вважайте все в них безпомилковим.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **рекурсія:** виклик функції, яка саме зараз виконується;

    **оператор остачі від ділення:** оператор `%`, який працює з цілими числами й повертає остачу від ділення одного числа на інше;

    **булевий вираз:** вираз, значення якого — `True` або `False`;

    **оператор порівняння:** оператор, що порівнює операнди: `==`, `!=`, `>`, `<`, `>=` і `<=`;

    **логічний оператор:** оператор для поєднання булевих виразів, зокрема `and`, `or` і `not`;

    **умовна інструкція:** інструкція, що керує ходом виконання залежно від умови;

    **умова:** булевий вираз в умовній інструкції, який визначає, яка гілка виконається;

    **блок:** одна чи кілька інструкцій із відступом, що вказує на їх належність до іншої інструкції;

    **гілка:** один із можливих варіантів послідовності інструкцій в умовній конструкції;

    **ланцюжок умов:** умовна інструкція з послідовністю альтернативних гілок;

    **вкладена умова:** умовна інструкція, розташована в одній із гілок іншої умовної інструкції;

    **рекурсивна функція:** функція, яка викликає саму себе;

    **базовий випадок:** гілка рекурсивної функції, яка не створює нового рекурсивного виклику;

    **нескінченна рекурсія:** рекурсія без базового випадку або така, що ніколи його не досягає.
    Зрештою вона спричиняє помилку часу виконання;

    **новий рядок:** символ, який створює розрив рядка між частинами тексту.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    У Marimo докладний traceback з'являється автоматично, якщо комірка завершується помилкою.
    Виконуйте вправи в комірках коду.

    ### Запитайте віртуального помічника

    - Запитайте віртуального помічника: «Для чого можна використовувати оператор остачі від ділення?»
    - У Python є оператори `and`, `or` і `not`, але немає оператора для виключного «або» (`xor`).
      Запитайте: «Що таке логічне виключне АБО і як обчислити його в Python?»

    У цьому розділі ми записували три гілки `if` і ланцюжком умов, і вкладеними умовами.
    Віртуальний помічник може перетворити один запис на інший.
    Наприклад, попросіть: «Перепиши цю інструкцію як ланцюжок умов».
    """)


@app.cell
def _():
    exercise_x = 5
    exercise_y = 7
    return exercise_x, exercise_y


@app.cell
def _(exercise_x, exercise_y):
    if exercise_x == exercise_y:
        print("x і y рівні")
    else:
        if exercise_x < exercise_y:
            print("x менше за y")
        else:
            print("x більше за y")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Запитайте віртуального помічника: «Перепиши цю інструкцію з однією умовою».
    """)


@app.cell
def _(exercise_x):
    if 0 < exercise_x:
        if exercise_x < 10:
            print("x — додатне однозначне число")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Бачимо, чи справиться віртуальний помічник зі спрощенням цієї зайвої складності.
    """)


@app.cell
def _(exercise_x):
    if 0 < exercise_x:
        if exercise_x < 10:
            print("x — додатне однозначне число")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ось спроба рекурсивної функції, яка рахує назад через два.
    """)


@app.function
def countdown_by_two(n: int) -> None:
    """Спроба рахувати назад через два, наведена для налагодження."""
    if n == 0:
        print("Старт!")
    else:
        print(n)
        countdown_by_two(n - 2)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Здається, вона працює:
    """)


@app.cell
def _():
    countdown_by_two(6)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Але в ній є помилка. Запитайте віртуального помічника, що не так і як це виправити. Вставте його розв'язок сюди й перевірте.
    """)


@app.cell
def _():
    solution_countdown = None
    solution_countdown


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Модуль `time` містить однойменну функцію `time`, яка повертає кількість секунд від початку Unix-епохи — 1 січня 1970 року, 00:00:00 UTC (координований всесвітній час).
    """)


@app.cell
def _():
    current_timestamp = time.time()
    current_timestamp


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    За допомогою цілочисельного ділення й оператора остачі обчисліть кількість днів від 1 січня 1970 року та поточний час у годинах, хвилинах і секундах.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Докладніше про модуль `time` — у [документації Python](https://docs.python.org/3/library/time.html).
    """)


@app.cell
def _():
    days_since_epoch = None
    hours_today = None
    minutes_today = None
    seconds_today = None
    days_since_epoch, hours_today, minutes_today, seconds_today


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Якщо є три палички, з них не завжди можна скласти трикутник.
    Наприклад, якщо одна паличка завдовжки 12 дюймів, а дві інші — по одному дюйму, короткі палички не зійдуться посередині.
    Для будь-яких трьох довжин можна перевірити, чи утворять вони трикутник:

    > Якщо будь-яка з трьох довжин більша за суму двох інших, трикутник скласти неможливо.
    > Інакше — можна.
    > Якщо сума двох довжин дорівнює третій, утворюється **вироджений трикутник**.

    Напишіть функцію `is_triangle`, яка приймає три цілі числа й виводить `Так` або `Ні` залежно від того, чи можна скласти трикутник із паличок такої довжини.
    Підказка: використайте ланцюжок умов.
    """)


@app.function
def is_triangle(side_one: int, side_two: int, side_three: int) -> None:
    """Місце для реалізації перевірки нерівності трикутника."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функцію на цих прикладах:
    """)


@app.cell
def _():
    is_triangle(4, 5, 6)


@app.cell
def _():
    is_triangle(1, 2, 3)


@app.cell
def _():
    is_triangle(6, 2, 3)


@app.cell
def _():
    is_triangle(1, 1, 12)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Який результат виведе ця програма?
    Намалюйте діаграму стека, яка показує стан програми в момент виведення результату.
    """)


@app.function
def recurse_stack(n: int, total: int) -> None:
    """Рекурсивно накопичує суму чисел від n до одиниці."""
    if n == 0:
        print(total)
    else:
        recurse_stack(n - 1, n + total)


@app.cell
def _():
    recurse_stack(3, 0)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Наступні вправи використовують модуль `jupyturtle`, описаний у розділі 4.
    Прочитайте функцію й спробуйте визначити, що вона робить.
    Потім запустіть її та перевірте здогад.
    Змінюйте `length`, `angle` і `factor`, щоб побачити їхній вплив.
    Якщо принцип роботи незрозумілий, попросіть віртуального помічника пояснити його.
    """)


@app.function
def draw(length: float) -> None:
    """Малює рекурсивне розгалуження заданої початкової довжини."""
    angle = 50
    factor = 0.6
    if length > 5:
        forward(length)
        left(angle)
        draw(factor * length)
        right(2 * angle)
        draw(factor * length)
        left(angle)
        back(length)


@app.cell
def _():
    make_turtle()
    draw(80)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Запитайте віртуального помічника: «Що таке крива Коха?»

    Щоб намалювати криву Коха довжини `x`:

    1. Намалюйте криву Коха довжини `x / 3`.
    2. Поверніть ліворуч на 60 градусів.
    3. Намалюйте криву Коха довжини `x / 3`.
    4. Поверніть праворуч на 120 градусів.
    5. Намалюйте криву Коха довжини `x / 3`.
    6. Поверніть ліворуч на 60 градусів.
    7. Намалюйте криву Коха довжини `x / 3`.

    Якщо `x` менше за `5`, намалюйте просто відрізок довжини `x`.
    Напишіть функцію `koch`, яка приймає `x` і малює криву Коха заданої довжини.
    """)


@app.function
def koch(x: float) -> None:
    """Місце для реалізації рекурсивної кривої Коха."""  # noqa: RUF002
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Результат має виглядати приблизно так:
    """)


@app.cell
def _():
    make_turtle()
    koch(120)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Коли `koch` запрацює, скористайтеся циклом, щоб намалювати три криві Коха у формі сніжинки.
    """)


@app.cell
def _():
    make_turtle(height=300)
    for _ in range(3):
        koch(120)
        right(120)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Віртуальні помічники знають функції з модуля `jupyturtle`, але існує багато версій цих функцій із різними назвами.
    Тому помічник може не зрозуміти, про яку саме версію йдеться.

    Додайте контекст перед запитанням.
    Наприклад, почніть із фрази «Ось програма з модулем `jupyturtle`», а тоді вставте один із прикладів цього розділу.
    Так помічник зможе написати код саме для цього модуля.

    Попросіть його створити програму для малювання трикутника Серпінського.
    Отриманий код стане гарною відправною точкою, але, можливо, потребуватиме налагодження.
    Якщо перша спроба не працює, розкажіть помічнику, що сталося, і попросіть допомоги або налагодьте код самостійно.
    """)


@app.function
def draw_sierpinski(length: float, depth: int) -> None:
    """Місце для реалізації трикутника Серпінського."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ось як може виглядати результат, хоча ваш малюнок може відрізнятися:
    """)


@app.cell
def _():
    make_turtle(height=200)
    draw_sierpinski(100, 3)
    render()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap05.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_04.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_06.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
