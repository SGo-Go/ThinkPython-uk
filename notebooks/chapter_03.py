# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
"""Ukrainian translation of Think Python, Chapter 3, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import traceback

    import marimo as mo


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_02.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_04.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Функції

    Це Marimo-версія зошита до розділу 3 книжки [*Think Python*, 3-тє видання](https://greenteapress.com/wp/think-python-3rd-edition) Аллена Б. Дауні.
    Доступний також [оригінальний зошит Jupyter англійською мовою](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap03.ipynb).

    У попередньому розділі ми використовували вбудовані функції Python, наприклад `int` і `float`, та функції з модуля `math`, наприклад `sqrt` і `pow`.
    У цьому розділі ви навчитеся створювати власні функції й викликати їх.
    Також побачите, як одна функція може викликати іншу.
    Для прикладів візьмемо короткі фрази й повторюваний текст.
    Можливість створювати власні функції — основа програмування.

    У цьому розділі з'явиться й нова інструкція — цикл `for`, який повторює обчислення.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Визначення нових функцій

    **Визначення функції** задає назву нової функції та послідовність інструкцій, які виконуються під час її виклику.
    Ось приклад:
    """)


@app.function
def print_lyrics():  # noqa: ANN201, D103
    print("Пишемо коротку функцію.")
    print("Потім викликаємо її ще раз.")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `def` — ключове слово, яке позначає визначення функції.
    Назва функції — `print_lyrics`.
    Будь-яка допустима назва змінної може бути й назвою функції.

    Порожні дужки після назви означають, що функція не приймає аргументів.

    Перший рядок визначення називають **заголовком**, решту — **тілом**.
    Заголовок має закінчуватися двокрапкою, а тіло потрібно відступити.
    За домовленістю використовують відступ у чотири пробіли.
    Тіло цієї функції містить дві інструкції `print`; загалом воно може містити будь-яку кількість інструкцій різних видів.

    Визначення створює **об'єкт-функцію**, який можна показати так:
    """)


@app.cell
def _():
    print_lyrics


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Результат показує, що `print_lyrics` — функція без аргументів. `__main__` — назва модуля, у якому її визначено.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер визначену функцію можна викликати так само, як вбудовану функцію Python.
    """)


@app.cell
def _():
    print_lyrics()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Під час запуску функція виконує інструкції з тіла й показує дві короткі фрази.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Параметри

    Деякі функції приймають **аргументи**.
    Наприклад, під час виклику `abs` передають число.
    Інші приймають більше одного аргументу: `math.pow` приймає основу та показник степеня.

    Ось визначення функції, яка приймає аргумент:
    """)


@app.function
def print_twice(string):  # noqa: ANN201, D103
    print(string)
    print(string)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Назва змінної в дужках — це **параметр**. Під час виклику функції значення аргументу присвоюється параметру. Наприклад:
    """)


@app.cell
def _():
    print_twice("Навчання, ")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Виклик цієї функції має такий самий ефект, якби ми присвоїли аргумент параметру, а потім виконали тіло функції:
    """)


@app.cell
def _():
    string = "Навчання, "
    print(string)
    print(string)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Як аргумент можна передати й змінну.
    """)


@app.cell
def _():
    line = "Навчання, "
    print_twice(line)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У цьому прикладі значення `line` присвоюється параметру `string`.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Виклики функцій

    Визначену функцію можна використовувати всередині іншої функції.
    Щоб це показати, створимо функції, які повторюють текст.
    """)


@app.function
def repeat(word, n):  # noqa: ANN201, D103
    print(word * n)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    За допомогою цієї функції повторимо перший рядок:
    """)


@app.cell
def _():
    spam = "Код, "
    repeat(spam, 4)
    return (spam,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб показати перші два рядки, визначимо нову функцію, яка використовує `repeat`.
    """)


@app.cell
def _(spam):
    def first_two_lines():
        repeat(spam, 4)
        repeat(spam, 4)

    return (first_two_lines,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер викличмо її.
    """)


@app.cell
def _(first_two_lines):
    first_two_lines()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб показати ще кілька рядків, визначимо іншу функцію, яка також використовує `repeat`.
    """)


@app.cell
def _(spam):
    def last_three_lines():
        repeat(spam, 2)
        print("Ось окремий рядок.")
        repeat(spam, 2)

    return (last_three_lines,)


@app.cell
def _(last_three_lines):
    last_three_lines()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Нарешті, об'єднаємо все у функцію, яка показує весь приклад.
    """)


@app.cell
def _(first_two_lines, last_three_lines):
    def print_verse():
        first_two_lines()
        last_three_lines()

    return (print_verse,)


@app.cell
def _(print_verse):
    print_verse()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Під час виклику `print_verse` запускається `first_two_lines`, яка викликає `repeat`, а та — `print`.
    Це чимало функцій.

    Звісно, можна було б обійтися меншою кількістю функцій.
    Мета прикладу — показати, як функції працюють разом.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Повторення

    Щоб показати більше одного куплету, можна скористатися інструкцією `for`.
    Ось простий приклад:
    """)


@app.cell
def _():
    for counter_value in range(2):
        print(counter_value)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перший рядок циклу — це заголовок, який закінчується двокрапкою.
    Другий рядок — тіло, перед яким потрібен відступ.

    Заголовок починається з ключового слова `for`, нової змінної `i` та ключового слова `in`.
    Функція `range` створює послідовність із двох значень: `0` і `1`.
    У Python зазвичай починають рахувати з нуля.

    Під час виконання циклу перше значення з `range` присвоюється `i`, а потім запускається `print` у тілі циклу й показує `0`.
    Коли тіло завершується, виконання повертається до заголовка; тому це називають **циклом**.
    На наступному кроці змінна отримує наступне значення з `range`, і цикл показує його.
    Коли значення закінчуються, цикл завершується.

    Ось як циклом `for` повторити приклад двічі:
    """)


@app.cell
def _(print_verse):
    for verse_number in range(2):
        print("Куплет", verse_number)
        print_verse()
        print()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Цикл `for` можна помістити всередину функції.
    Наприклад, `print_n_verses` приймає параметр `n` — ціле число — і показує задану кількість куплетів.
    """)


@app.cell
def _(print_verse):
    def print_n_verses(n):
        for _verse_index in range(n):
            print_verse()
            print()

    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У цьому прикладі ми не використовуємо `verse_index` у тілі циклу, але в заголовку все одно має бути назва змінної.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Змінні й параметри локальні

    Змінна, створена всередині функції, є **локальною**: вона існує лише всередині цієї функції.
    Наприклад, наступна функція приймає два аргументи, об'єднує їх і двічі показує результат.
    """)


@app.function
def cat_twice(part1, part2):  # noqa: ANN201, D103
    cat = part1 + part2
    print_twice(cat)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ось приклад її використання:
    """)


@app.cell
def _():
    line1 = "Погляньмо на задачу з іншого боку. "
    line2 = "Крок за кроком знайдемо розв'язок."
    cat_twice(line1, line2)
    return line1, line2


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Під час виконання `cat_twice` створюється локальна змінна `cat`; після завершення функції вона зникає.
    Спробуймо показати її — отримаємо `NameError`:
    """)


@app.cell
def _():
    eval("cat")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Поза функцією `cat` не визначена.
    Параметри теж локальні.
    Наприклад, поза `cat_twice` не існують `part1` і `part2`.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Діаграми стеку

    Щоб відстежувати, які змінні доступні в різних місцях, іноді корисно намалювати **діаграму стеку**.
    Як і діаграми стану, вона показує значення змінних, але також показує, до якої функції належить кожна змінна.

    Кожен виклик функції зображають **кадром**: прямокутником із назвою функції зовні та її параметрами й локальними змінними всередині.
    Ось діаграма стеку для попереднього прикладу.
    """)


@app.cell(hide_code=True)
def _(line1, line2):
    stack_frames = [
        ("__main__", [("line1", repr(line1)), ("line2", repr(line2))]),
        ("cat_twice", [("part1", repr(line1)), ("part2", repr(line2)), ("cat", repr(line1 + line2))]),
        ("print_twice", [("string", repr(line1 + line2))]),
        ("print", [("?", repr(line1 + line2))]),
    ]
    frame_html = "".join(
        '<section style="border:1px solid #87939b;border-radius:4px;padding:8px 12px;margin:6px 0">'
        f'<strong>{name}</strong><div style="margin-top:5px">'
        + "".join(f"<code>{key} = {value}</code><br>" for key, value in variables)
        + "</div></section>"
        for name, variables in stack_frames
    )
    mo.Html(f'<div style="max-width:38em">{frame_html}</div>')


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кадри розташовані стосом, який показує ланцюжок викликів.
    Якщо читати знизу вгору, `print` викликала `print_twice`, її — `cat_twice`, а ту — `__main__`, спеціальна назва найверхнішого кадру.
    Змінні, створені поза функціями, належать до `__main__`.

    У кадрі `print` знак питання позначає невідому нам назву параметра.
    Якщо цікаво, запитайте віртуального помічника: «Які параметри має функція `print` у Python?»
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Traceback

    Коли під час виконання функції стається помилка, Python показує назву функції, яка виконувалася, назву функції, що її викликала, і так далі вгору стеком.
    Подивімося на приклад: визначимо версію `print_twice` з помилкою — вона спробує показати `cat`, локальну змінну іншої функції.
    """)


@app.function
def print_twice_with_error(string):  # noqa: ANN201, D103
    print(eval("cat"))
    print(eval("cat"))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер викличмо `cat_twice` із цією помилковою версією `print_twice`:
    """)


@app.cell
def _(line1, line2):
    traceback_text = ""
    try:

        def cat_twice_with_error(part1, part2):
            cat = part1 + part2
            print_twice_with_error(cat)

        cat_twice_with_error(line1, line2)
    except NameError:
        traceback_text = traceback.format_exc()
    mo.md(f"```text\n{traceback_text}\n```")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Повідомлення містить **traceback** — послідовність викликів, активних під час помилки.
    Тут видно, що `cat_twice` викликала `print_twice`, а помилка сталася всередині `print_twice`.

    Порядок функцій у traceback такий самий, як порядок кадрів на діаграмі стеку.
    Функція, яка виконувалася під час помилки, розташована внизу.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Навіщо потрібні функції?

    Поки може бути неочевидно, навіщо ділити програму на функції.
    Ось кілька причин:

    - Нова функція дає змогу назвати групу інструкцій, завдяки чому програму легше читати й налагоджувати.
    - Функції зменшують програму, прибираючи повтори.
      Якщо пізніше потрібно щось змінити, це можна зробити в одному місці.
    - Поділ довгої програми на функції дає змогу налагоджувати частини окремо, а потім зібрати їх у робочу програму.
    - Добре спроєктовані функції часто корисні в багатьох програмах.
      Написавши й перевіривши функцію, її можна використовувати повторно.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Налагодження може дратувати, але водночас бути складним, цікавим і навіть захопливим.
    Це одна з найважливіших навичок, яких можна навчитися.

    У чомусь налагодження схоже на детективну роботу: ви отримуєте підказки й маєте з'ясувати, які події призвели до результату.

    Налагодження також схоже на експериментальну науку.
    Коли з'являється гіпотеза про причину проблеми, змініть програму й запустіть її ще раз.
    Якщо гіпотеза правильна, можна передбачити результат зміни й наблизитися до робочої програми.
    Якщо ні — потрібно сформулювати нову гіпотезу.

    Для декого програмування й налагодження — це майже те саме: програму поступово налагоджують, доки вона не робитиме те, що потрібно.
    Починайте з робочої програми й вносьте невеликі зміни, перевіряючи кожну.

    Якщо налагодження забирає багато часу, можливо, ви пишете надто багато коду до першої перевірки.
    Менші кроки можуть допомогти рухатися швидше.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **визначення функції:** інструкція, що створює функцію;

    **заголовок:** перший рядок визначення функції;

    **тіло:** послідовність інструкцій усередині визначення функції;

    **об'єкт-функція:** значення, створене визначенням функції.
    Назва функції — це змінна, яка посилається на об'єкт-функцію;

    **параметр:** назва, яку функція використовує для посилання на передане їй значення;

    **цикл:** інструкція, яка запускає одну або кілька інструкцій, часто багаторазово;

    **локальна змінна:** змінна, визначена всередині функції й доступна лише там;

    **діаграма стеку:** графічне зображення стеку викликів функцій, їхніх змінних і значень, на які вони посилаються;

    **кадр:** прямокутник на діаграмі стеку, що позначає виклик функції та містить її локальні змінні й параметри;

    **traceback:** список активних викликів функцій, який показується під час винятку.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    У Marimo докладне повідомлення про помилку з'явиться, якщо комірка завершиться помилкою.
    Виконуйте вправи в нових комірках коду.

    ### Запитайте віртуального помічника

    За домовленістю інструкції у функції або циклі `for` мають відступ у чотири пробіли.
    Але не всі погоджуються з цією домовленістю.
    Якщо цікава історія цієї дискусії, запитайте: «Розкажи про пробіли й табуляцію в Python».

    Віртуальні помічники добре пишуть невеликі функції:

    1. Попросіть помічника: «Напиши функцію `repeat`, яка приймає рядок і ціле число та показує рядок задану кількість разів».
    2. Якщо у відповіді є цикл `for`, запитайте: «Чи можна зробити це без циклу `for`?»
    3. Виберіть іншу функцію з цього розділу й попросіть помічника її написати.
       Спробуйте точно описати потрібну поведінку, використовуючи вивчені терміни.

    Віртуальні помічники також можуть допомогти налагодити функцію.
    Запитайте, що не так у такому варіанті `print_twice`:

    ```python
    def print_twice(string):
        print(cat)
        print(cat)
    ```

    Якщо якась із наступних вправ не виходить, попросіть помічника про підказку.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть функцію `print_right`, яка приймає рядок `text` і додає на початок стільки пробілів, щоб остання літера опинилася в 40-му стовпці.
    """)


@app.cell
def _():
    print_right_solution = None
    print_right_solution


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Підказка: використайте `len`, оператор об'єднання рядків (`+`) і оператор повторення рядка (`*`).

    Перевірте, що ваша функція працює так:

    ```text
                                       Python
                                    Друкуй
                                 Праворуч
    ```
    """)


@app.cell
def _():
    print_right_example = None
    print_right_example


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть функцію `triangle`, яка приймає рядок і ціле число та друкує піраміду заданої висоти, утворену копіями рядка.
    Наприклад, піраміду з п'яти рядків можна побудувати з літери `L`:

    ```text
    L
    LL
    LLL
    LLLL
    LLLLL
    ```
    """)


@app.cell
def _():
    triangle_solution = None
    triangle_solution


@app.cell
def _():
    triangle_example = None
    triangle_example


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть функцію `rectangle`, яка приймає рядок і два цілі числа та друкує прямокутник заданих розмірів із копій рядка.
    Наприклад, прямокутник завширшки 5 і заввишки 4 можна побудувати з літери `H`:

    ```text
    HHHHH
    HHHHH
    HHHHH
    HHHHH
    ```
    """)


@app.cell
def _():
    rectangle_solution = None
    rectangle_solution


@app.cell
def _():
    rectangle_example = None
    rectangle_example


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Пісня *99 Bottles of Beer* складається з повторюваних куплетів зі зворотним відліком від 99 пляшок до нуля.
    Кількість пляшок у кожному куплеті зменшується на одну.

    Напишіть функцію `bottle_verse`, яка приймає число й показує куплет, що починається з цієї кількості пляшок.
    Спершу можна створити функції для першого, другого й останнього рядків, а потім використати їх у `bottle_verse`.
    """)


@app.cell
def _():
    bottle_helper_solution = None
    bottle_helper_solution


@app.cell
def _():
    bottle_verse_solution = None
    bottle_verse_solution


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Після визначення функції викличте її, щоб показати перший куплет:
    """)


@app.cell
def _():
    bottle_verse_example = None
    bottle_verse_example


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб показати всю пісню, можна використати цикл `for`, який відраховує від `99` до `1`.
    Поки що не обов'язково повністю розуміти цей приклад: цикли `for` і функцію `range` ми докладніше розглянемо пізніше.
    """)


@app.cell
def _():
    bottle_countdown_example = None
    bottle_countdown_example


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap03.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_02.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_04.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
