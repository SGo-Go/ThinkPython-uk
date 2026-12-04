# Ukrainian translation of Think Python by Allen B. Downey, 3rd edition, by SGo-Go.
# Licensed under CC BY-NC-SA 4.0.
"""Ukrainian translation of Think Python, Chapter 6, adapted for Marimo."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import math

    import marimo as mo


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Значення, що повертаються

    У попередніх розділах ми використовували вбудовані функції, наприклад `abs` і `round`, а також функції з модуля `math`, як-от `sqrt` і `pow`.
    Під час виклику така функція повертає значення, яке можна присвоїти змінній або використати як частину виразу.

    Написані нами функції були іншими.
    Деякі з них виводили значення за допомогою `print`, інші малювали фігури черепашкою.
    Але вони не повертали значень, які можна присвоїти змінним або використати у виразах.

    У цьому розділі навчимося писати функції, що повертають значення.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Деякі функції повертають значення

    Результат виклику функції на кшталт `math.sqrt` називається **значенням, що повертається**.
    Якщо виклик функції стоїть наприкінці комірки, Marimo одразу показує це значення.
    """)
    return


@app.cell
def _():
    math.sqrt(42 / math.pi)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо присвоїти значення, що повертається, змінній, воно не відображається автоматично.
    """)
    return


@app.cell
def _():
    radius = math.sqrt(42 / math.pi)
    return (radius,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Але його можна показати пізніше.
    """)
    return


@app.cell
def _(radius):
    radius
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Або використати як частину виразу.
    """)
    return


@app.cell
def _(radius):
    radius + math.sqrt(42 / math.pi)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ось приклад функції, що повертає значення.
    """)
    return


@app.cell
def _():
    def circle_area(radius: float) -> float:
        area = math.pi * radius**2
        return area

    return (circle_area,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `circle_area` отримує параметр `radius` і обчислює площу круга з таким радіусом. Останній рядок — інструкція `return`, яка повертає значення `area`. Якщо викликати функцію, Marimo покаже результат.
    """)
    return


@app.cell
def _(circle_area, radius):
    circle_area(radius)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Значення, що повертається, можна присвоїти змінній.
    """)
    return


@app.cell
def _(circle_area, radius):
    circle_area_result = circle_area(radius)
    return (circle_area_result,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Або використати як частину виразу.
    """)
    return


@app.cell
def _(circle_area, radius):
    circle_area(radius) + 2 * circle_area(radius / 2)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Пізніше можна показати значення, присвоєне змінній.
    """)
    return


@app.cell
def _(circle_area_result):
    circle_area_result
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Але змінна `area` недоступна за межами функції.
    """)
    return


@app.cell
def _():
    local_variable_error = ""
    try:
        area
    except NameError:
        local_variable_error = "NameError: змінна `area` локальна для функції"
    mo.md(local_variable_error)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `area` — локальна змінна функції, тому звернутися до неї ззовні не можна.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## А деякі повертають None

    Якщо функція не має інструкції `return`, вона повертає `None` — спеціальне значення, подібне до `True` і `False`.
    Наприклад, ось функція `repeat` із третього розділу:
    """)
    return


@app.cell
def _():
    def repeat(word: str, count: int) -> None:
        print(word * count)

    return (repeat,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Виклик виводить перший рядок пісні «Фінляндія» гурту Monty Python.
    """)
    return


@app.cell
def _(repeat):
    repeat("Фінляндія, ", 3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція використовує `print`, щоб вивести рядок, але не повертає значення через `return`. Якщо присвоїти результат змінній, рядок усе одно буде виведено.
    """)
    return


@app.cell
def _(repeat):
    repeat_result = repeat("Фінляндія, ", 3)
    return (repeat_result,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо показати значення змінної, нічого не з'явиться.
    """)
    return


@app.cell
def _(repeat_result):
    repeat_result
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Насправді `repeat_result` має значення, але Marimo не показує `None` як звичайний результат. Його можна вивести явно:
    """)
    return


@app.cell
def _(repeat_result):
    print(repeat_result)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Значення, що повертається з `repeat`, — `None`. Ось подібна функція, яка повертає значення:
    """)
    return


@app.cell
def _():
    def repeat_string(word: str, count: int) -> str:
        return word * count

    return (repeat_string,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    В інструкції `return` можна використовувати вираз, а не лише змінну. Цього разу результат можна присвоїти змінній, не виводячи нічого під час виконання функції.
    """)
    return


@app.cell
def _(repeat_string):
    spam_line = repeat_string("Спам, ", 4)
    return (spam_line,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Пізніше можна показати значення, присвоєне змінній `line`.
    """)
    return


@app.cell
def _(spam_line):
    spam_line
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Таку функцію називають **чистою функцією**: вона нічого не виводить і не має інших побічних ефектів, крім повернення значення.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Значення, що повертаються, й умовні конструкції

    Якби Python не мав `abs`, її можна було б написати так:
    """)
    return


@app.cell
def _():
    def absolute_value(value: float) -> float:
        if value < 0:
            return -value
        else:
            return value

    return (absolute_value,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо `value` від'ємне, перша інструкція `return` повертає `-value`, і функція одразу завершується.
    Інакше друга інструкція повертає `value`, і функція також завершується.
    Отже, ця функція правильна.

    Якщо використовуєте `return` в умовних гілках, переконайтеся, що кожен можливий шлях виконання доходить до інструкції `return`.
    Ось неправильний варіант `absolute_value`:
    """)
    return


@app.cell
def _():
    def absolute_value_missing_return(value: float) -> float | None:
        if value < 0:
            return -value
        if value > 0:
            return value
        return None

    return (absolute_value_missing_return,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірмо, що повертає ця функція для аргументу `0`.
    """)
    return


@app.cell
def _(absolute_value_missing_return):
    absolute_value_missing_return(0)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для `0` жодна умова не істинна, тому функція завершується без `return` і повертає `None`. Ось ще один варіант із зайвою інструкцією `return` наприкінці:
    """)
    return


@app.cell
def _():
    def absolute_value_dead_code(value: float) -> float | str:
        if value < 0:
            return -value
        else:
            return value
        return "Цей код недосяжний"

    return (absolute_value_dead_code,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо `value` від'ємне, виконується перша інструкція `return`; інакше — друга.
    В обох випадках третя інструкція недосяжна.

    Код, який ніколи не виконується, називається **мертвим кодом**.
    Зазвичай він не шкодить, але часто свідчить про непорозуміння й може збивати читача з пантелику.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Поетапна розробка

    Що більші функції ви пишете, то більше часу можете витрачати на налагодження.
    Щоб працювати зі складнішими програмами, спробуйте **поетапну розробку**: додавайте й перевіряйте лише невелику частину коду за раз.

    Наприклад, знайдемо відстань між точками $(x_1, y_1)$ і $(x_2, y_2)$.
    За теоремою Піфагора:

    $$\mathrm{відстань} = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

    Спочатку визначимо параметри функції `distance` та її результат.
    Параметрами будуть координати точок, а результатом — відстань.
    Почнімо з начерку функції:
    """)
    return


@app.cell
def _():
    def distance_outline(x1: float, y1: float, x2: float, y2: float) -> float:
        return 0.0

    return (distance_outline,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ця версія ще не обчислює відстань і завжди повертає нуль. Але функція вже має результат, тож її можна перевірити до того, як ускладнювати.
    """)
    return


@app.cell
def _(distance_outline):
    distance_outline(1, 2, 4, 6)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Горизонтальна відстань у цьому прикладі дорівнює `3`, а вертикальна — `4`, тож правильна відповідь `5`, гіпотенуза трикутника `3-4-5`. Під час тестування корисно знати правильну відповідь. Тепер додамо проміжні значення:
    """)
    return


@app.cell
def _():
    def distance_deltas(x1: float, y1: float, x2: float, y2: float) -> float:
        dx = x2 - x1
        dy = y2 - y1
        print("dx дорівнює", dx)
        print("dy дорівнює", dy)
        return 0.0

    return (distance_deltas,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо функція працює, вона має вивести `dx дорівнює 3` і `dy дорівнює 4`. Так ми перевіримо аргументи й перші обчислення.
    """)
    return


@app.cell
def _(distance_deltas):
    distance_deltas(1, 2, 4, 6)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Далі обчислимо суму квадратів `dx` і `dy`:
    """)
    return


@app.cell
def _():
    def distance_squares(x1: float, y1: float, x2: float, y2: float) -> float:
        dx = x2 - x1
        dy = y2 - y1
        sum_squares = dx**2 + dy**2
        print("Сума квадратів:", sum_squares)
        return 0.0

    return (distance_squares,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Запустімо функцію ще раз. Сума квадратів має дорівнювати `25`.
    """)
    return


@app.cell
def _(distance_squares):
    distance_squares(1, 2, 4, 6)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Нарешті, використаємо `math.sqrt`, щоб обчислити відстань:
    """)
    return


@app.cell
def _():
    def distance_display(x1: float, y1: float, x2: float, y2: float) -> None:
        dx = x2 - x1
        dy = y2 - y1
        sum_squares = dx**2 + dy**2
        result = math.sqrt(sum_squares)
        print("Відстань:", result)

    return (distance_display,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірмо її:
    """)
    return


@app.cell
def _(distance_display):
    distance_display(1, 2, 4, 6)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Відстань обчислено правильно, але функція лише виводить результат, а сама повертає `None`. Замінимо `print` на `return`.
    """)
    return


@app.cell
def _():
    def distance(x1: float, y1: float, x2: float, y2: float) -> float:
        dx = x2 - x1
        dy = y2 - y1
        sum_squares = dx**2 + dy**2
        return math.sqrt(sum_squares)

    return (distance,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ця версія `distance` — чиста функція. Під час виклику відображається лише результат.
    """)
    return


@app.cell
def _(distance):
    distance(1, 2, 4, 6)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо присвоїти результат змінній, нічого не відобразиться.
    """)
    return


@app.cell
def _(distance):
    measured_distance = distance(1, 2, 4, 6)
    return (measured_distance,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Інструкції `print`, використані для налагодження, можна прибрати після завершення роботи. Такий допоміжний код називається **риштуванням**: він допомагає будувати програму, але не входить до остаточного результату.

    У поетапній розробці важливо починати з робочої програми, вносити невеликі зміни й перевіряти їх; використовувати змінні для проміжних значень; прибирати риштування після завершення.
    Якщо виникне помилка, буде зрозуміло, де її шукати.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Булеві функції

    Функції можуть повертати булеві значення `True` і `False`.
    Це зручно для оформлення складної перевірки окремою функцією.
    Наприклад, `is_divisible` перевіряє, чи ділиться `x` на `y` без остачі:
    """)
    return


@app.cell
def _():
    def is_divisible(x: int, y: int) -> bool:
        if x % y == 0:
            return True
        else:
            return False

    return (is_divisible,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ось як нею скористатися:
    """)
    return


@app.cell
def _(is_divisible):
    is_divisible(6, 4)
    return


@app.cell
def _(is_divisible):
    is_divisible(6, 3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оскільки результат `x % y == 0` уже є булевим, функцію можна записати коротше — безпосередньо повернути цей вираз.
    """)
    return


@app.cell
def _():
    def is_divisible_concise(x: int, y: int) -> bool:
        return x % y == 0

    return (is_divisible_concise,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Булеві функції часто використовують в умовних інструкціях.
    """)
    return


@app.cell
def _(is_divisible_concise):
    if is_divisible_concise(6, 2):
        print("ділиться без остачі")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Може виникнути спокуса написати так:
    """)
    return


@app.cell
def _(is_divisible_concise):
    if is_divisible_concise(6, 2) == True:  # noqa: E712
        print("ділиться без остачі")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Але порівняння з `True` зайве.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Рекурсія зі значеннями, що повертаються

    Тепер ми можемо писати рекурсивні функції, які повертають значення.
    Це важливий рубіж: доступної нам підмножини Python уже достатньо для будь-якого обчислення, описаного алгоритмом; її називають **машиною Тюрінга повною**.

    Розгляньмо кілька рекурсивних математичних функцій.
    Рекурсивне означення посилається на саму величину, яку визначає.
    Справді колове означення було б некорисним:

    > вороняче: прикметник, що описує щось вороняче.

    А означення факторіала, який позначають символом $!$, має зміст:

    $$\begin{aligned}
    0! &= 1 \\
    n! &= n\,(n-1)!
    \end{aligned}$$

    Факторіал нуля дорівнює одиниці, а факторіал будь-якого іншого числа `n` — це `n`, помножене на факторіал `n - 1`.
    Рекурсивне математичне означення можна перетворити на програму.
    Почнімо з функції, яка отримує `n` і завжди повертає нуль.
    """)
    return


@app.cell
def _():
    def factorial_initial(n: int) -> int:
        return 0

    return (factorial_initial,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Додаймо першу частину означення: якщо аргумент дорівнює `0`, повертаємо `1`.
    """)
    return


@app.cell
def _():
    def factorial_base(n: int) -> int:
        if n == 0:
            return 1
        else:
            return 0

    return (factorial_base,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо `n` не дорівнює нулю, потрібно рекурсивно обчислити факторіал `n - 1`, а потім помножити результат на `n`.
    """)
    return


@app.cell
def _():
    def factorial_recursive(n: int) -> int:
        if n == 0:
            return 1
        else:
            recursive_result = factorial_recursive(n - 1)
            return n * recursive_result

    return (factorial_recursive,)


@app.cell
def _(factorial_recursive):
    factorial_recursive(3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Виконання `factorial_recursive(3)` починається з `n = 3` і рекурсивно доходить до `n = 0`.
    Базовий випадок повертає `1`; далі результат множиться послідовно на `1`, `2` і `3`, тож остаточна відповідь — `6`.

    Діаграма стека показує кадри й значення, що повертаються:

    | `n` | результат рекурсивного виклику | значення, що повертається |
    | --: | --: | --: |
    | 3 | 2 | 6 |
    | 2 | 1 | 2 |
    | 1 | 1 | 1 |
    | 0 | немає | 1 |

    У кожному кадрі результат дорівнює добутку `n` і результату рекурсивного виклику.
    У базовому кадрі локальна змінна для результату рекурсивного виклику не створюється.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Стрибок віри

    Стежити за кожним кроком виконання програми можна, але швидко стає важко.
    Альтернатива — **стрибок віри**: зустрівши виклик функції, припускайте, що вона працює правильно й повертає належний результат.

    Використовуючи вбудовані функції, ми вже так робимо.
    Викликаючи `abs` або `math.sqrt`, ми не перевіряємо їхній код, а довіряємо результату.
    Так само можна користуватися власною перевіреною функцією `is_divisible`, не перечитуючи її тіло.

    Це працює і для рекурсивних програм.
    Зустрівши рекурсивний виклик, припустіть, що функція правильно обчислює факторіал `n - 1`, і запитайте себе: чи можна тоді знайти факторіал `n`?
    Рекурсивне означення підказує відповідь: достатньо помножити на `n`.

    Дивно довіряти функції, яку ще не завершено, але саме тому цей прийом називається стрибком віри.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Числа Фібоначчі

    Після факторіала найпоширеніший приклад рекурсивної функції — `fibonacci`:

    $$\begin{aligned}
    \mathrm{fibonacci}(0) &= 0 \\
    \mathrm{fibonacci}(1) &= 1 \\
    \mathrm{fibonacci}(n) &= \mathrm{fibonacci}(n-1) + \mathrm{fibonacci}(n-2)
    \end{aligned}$$

    У Python це можна записати так:
    """)
    return


@app.cell
def _():
    def fibonacci(n: int) -> int:
        if n == 0:
            return 0
        elif n == 1:
            return 1
        else:
            return fibonacci(n - 1) + fibonacci(n - 2)

    return (fibonacci,)


@app.cell
def _(fibonacci):
    fibonacci(10)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо намагатися простежити виконання навіть для невеликого `n`, легко заплутатися. Стрибок віри дає змогу вважати обидва рекурсивні виклики правильними й зосередитися на останньому `return`. Такий спосіб обчислення Фібоначчі дуже неефективний; у десятому розділі розглядається поліпшення.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Перевірка типів

    Що станеться, якщо передати `1.5` у функцію `factorial_recursive`?
    """)
    return


@app.cell
def _(factorial_recursive):
    recursion_failure = ""
    try:
        factorial_recursive(1.5)
    except RecursionError:
        recursion_failure = "RecursionError: рекурсія не досягла базового випадку"
    mo.md(recursion_failure)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Виникає нескінченна рекурсія, хоча є базові випадки для `n == 0` та `n == 1`. Дробове значення їх пропускає: послідовність починається з `1.5`, потім `0.5`, `-0.5` і далі зменшується, ніколи не дорівнюючи нулю. Щоб уникнути цього, можна перевірити тип аргументу за допомогою `isinstance`.
    """)
    return


@app.cell
def _():
    isinstance(3, int)
    return


@app.cell
def _():
    isinstance(1.5, int)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ось версія функції `factorial` із перевіркою аргументу:
    """)
    return


@app.cell
def _():
    def factorial_checked(n: int) -> int | None:
        if not isinstance(n, int):
            print("факторіал визначений лише для цілих чисел")
            return None
        elif n < 0:
            print("факторіал не визначений для від'ємних чисел")
            return None
        elif n == 0:
            return 1
        else:
            return n * factorial_checked(n - 1)

    return (factorial_checked,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Спершу функція перевіряє, чи є `n` цілим числом. Якщо ні, вона виводить повідомлення й повертає `None`.
    """)
    return


@app.cell
def _(factorial_checked):
    factorial_checked("жабка")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Потім перевіряється, чи не є `n` від'ємним. Якщо так, функція повідомляє про помилку й повертає `None`.
    """)
    return


@app.cell
def _(factorial_checked):
    factorial_checked(-2)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо обидві перевірки пройдено, `n` — невід'ємне ціле число, отже рекурсія завершиться. Перевірка типів і значень параметрів функції називається **перевіркою вхідних даних**.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Поділ великої програми на менші функції створює природні контрольні точки для налагодження.
    Якщо функція працює неправильно, розгляньте три можливості:

    - Аргументи функції неправильні: порушено передумову.
    - У самій функції є помилка: порушено постумову.
    - Викликач неправильно використовує значення, що повертається.

    Щоб перевірити аргументи, можна на початку функції вивести їхні значення й типи або явно перевірити передумови.
    Якщо аргументи правильні, виводьте значення перед кожною інструкцією `return`.
    Також перевірте виклик функції: чи правильно використано результат і чи його взагалі використано.

    Виведення значень на початку й наприкінці функції робить послідовність виконання помітнішою.
    Ось версія `factorial` із такими повідомленнями:
    """)
    return


@app.cell
def _():
    def factorial_traced(n: int) -> int:
        indentation = " " * (4 * n)
        print(indentation, "factorial", n)
        if n == 0:
            print(indentation, "повертає 1")
            return 1
        else:
            recursive_result = factorial_traced(n - 1)
            result = n * recursive_result
            print(indentation, "повертає", result)
            return result

    return (factorial_traced,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Змінна `indentation` задає відступ у виведенні. Подивімося на результат виклику `factorial_traced(3)`:
    """)
    return


@app.cell
def _(factorial_traced):
    factorial_traced(3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Таке виведення допомагає побачити хід виконання. На створення корисного риштування потрібен час, але воно може значно спростити налагодження.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **значення, що повертається:** результат функції; якщо виклик функції використано як вираз, це значення виразу;

    **чиста функція:** функція, що нічого не виводить і не має побічних ефектів, крім повернення значення;

    **мертвий код:** частина програми, яка ніколи не виконується, часто тому, що розташована після `return`;

    **поетапна розробка:** спосіб створення програми, який дає змогу уникати налагодження великих змін, додаючи й перевіряючи невеликі частини коду;

    **риштування:** допоміжний код, який використовують під час розробки, але не залишають в остаточній версії;

    **машина Тюрінга повна:** мова або її підмножина, здатна виконати будь-яке обчислення, описане алгоритмом;

    **перевірка вхідних даних:** перевірка типів і значень параметрів функції.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    У Marimo докладні повідомлення про помилки доступні автоматично.

    ### Запитайте у віртуального помічника

    У цьому розділі ми бачили неправильну функцію, яка іноді завершується без повернення значення:
    """)
    return


@app.cell
def _():
    def absolute_value_wrong_example(value: float) -> float | None:
        if value < 0:
            return -value
        if value > 0:
            return value
        return None

    return (absolute_value_wrong_example,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А ось функція з мертвим кодом наприкінці:
    """)
    return


@app.cell
def _():
    def absolute_value_extra_return_example(value: float) -> float | str:
        if value < 0:
            return -value
        else:
            return value
        return "Цей код недосяжний"

    return (absolute_value_extra_return_example,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    І приклад, який правильний, але написаний неідіоматично:
    """)
    return


@app.cell
def _():
    def is_divisible_verbose(x: int, y: int) -> bool:
        if x % y == 0:
            return True
        else:
            return False

    return (is_divisible_verbose,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Запитайте віртуального помічника, що не так із кожною функцією та чи можна поліпшити стиль. Потім попросіть написати функцію, яка отримує координати двох точок і обчислює відстань між ними. Порівняйте результат із `distance` з цього розділу.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Використовуючи поетапну розробку, напишіть функцію `hypot`, яка повертає довжину гіпотенузи прямокутного трикутника за довжинами двох катетів.
    У модулі `math` є функція з такою самою назвою, але в цій вправі її використовувати не можна.
    Навіть якщо знаєте розв'язок, почніть із функції, яка завжди повертає `0`, і змінюйте її поступово, перевіряючи кожен крок.
    Зрештою функція має лише повертати значення, а не виводити його.
    """)
    return


@app.cell
def _():
    def hypot(first_leg: float, second_leg: float) -> float:
        pass

    return (hypot,)


@app.cell
def _(hypot):
    hypot(3, 4)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть булеву функцію `is_between(x, y, z)`, яка повертає `True`, якщо $x < y < z$ або $z < y < x$, і `False` в інших випадках.
    """)
    return


@app.cell
def _():
    def is_between(x: float, y: float, z: float) -> bool | None:
        pass

    return (is_between,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функцію на цих прикладах:
    """)
    return


@app.cell
def _(is_between):
    is_between(1, 2, 3)  # має бути True
    return


@app.cell
def _(is_between):
    is_between(3, 2, 1)  # має бути True
    return


@app.cell
def _(is_between):
    is_between(1, 3, 2)  # має бути False
    return


@app.cell
def _(is_between):
    is_between(2, 3, 1)  # має бути False
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Функцію Акермана $A(m, n)$ визначено так:

    $$\begin{aligned}
    A(m, n) = \begin{cases}
        n+1 & \text{якщо } m = 0 \\
        A(m-1, 1) & \text{якщо } m > 0 \text{ і } n = 0 \\
        A(m-1, A(m, n-1)) & \text{якщо } m > 0 \text{ і } n > 0.
    \end{cases}
    \end{aligned}$$

    Напишіть функцію `ackermann`, яка обчислює значення цієї функції.
    Що станеться під час виклику `ackermann(5, 5)`?
    """)
    return


@app.cell
def _():
    def ackermann(m: int, n: int) -> int | None:
        pass

    return (ackermann,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функцію на прикладах:
    """)
    return


@app.cell
def _(ackermann):
    ackermann(3, 2)  # має бути 29
    return


@app.cell
def _(ackermann):
    ackermann(3, 3)  # має бути 61
    return


@app.cell
def _(ackermann):
    ackermann(3, 4)  # має бути 125
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для значень, більших за `4`, можна отримати `RecursionError`. Після реалізації функції перевірте це окремо й додайте `print` на її початку, щоб побачити параметри під час викликів.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Число $a$ є степенем числа $b$, якщо воно ділиться на $b$, а частка $a/b$ також є степенем $b$.
    Напишіть `is_power(a, b)`, яка повертає `True`, якщо `a` є степенем `b`.
    Подумайте про базовий випадок.
    """)
    return


@app.cell
def _():
    def is_power(a: int, b: int) -> bool | None:
        pass

    return (is_power,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функцію на цих прикладах:
    """)
    return


@app.cell
def _(is_power):
    is_power(65536, 2)  # має бути True
    return


@app.cell
def _(is_power):
    is_power(27, 3)  # має бути True
    return


@app.cell
def _(is_power):
    is_power(24, 2)  # має бути False
    return


@app.cell
def _(is_power):
    is_power(1, 17)  # має бути True
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Найбільший спільний дільник (НСД) чисел $a$ і $b$ — це найбільше число, на яке обидва діляться без остачі.
    Один зі способів знайти НСД спирається на спостереження: якщо `r` — остача від ділення `a` на `b`, то $\gcd(a, b) = \gcd(b, r)$.
    Базовий випадок: $\gcd(a, 0) = a$.

    Напишіть функцію `gcd(a, b)`, яка повертає найбільший спільний дільник.
    """)
    return


@app.cell
def _():
    def gcd(a: int, b: int) -> int | None:
        pass

    return (gcd,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функцію на прикладах:
    """)
    return


@app.cell
def _(gcd):
    gcd(12, 8)  # має бути 4
    return


@app.cell
def _(gcd):
    gcd(13, 17)  # має бути 1
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).
    """)
    return


if __name__ == "__main__":
    app.run()
