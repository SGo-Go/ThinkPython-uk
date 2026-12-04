# Ukrainian translation of Think Python by Allen B. Downey, 3rd edition, by SGo-Go.
# Licensed under CC BY-NC-SA 4.0.
"""Ukrainian translation of Think Python, Chapter 2, adapted for Marimo."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import math
    from keyword import kwlist

    import marimo as mo


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Змінні та інструкції

    Це Marimo-версія зошита до розділу 2 книжки [*Think Python*, 3-тє видання](https://greenteapress.com/wp/think-python-3rd-edition) Аллена Б. Дауні.
    Доступний також [оригінальний зошит Jupyter англійською мовою](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap02.ipynb).

    У попередньому розділі ми використовували оператори, щоб записувати вирази для арифметичних обчислень.
    У цьому розділі ви дізнаєтеся про змінні й інструкції, інструкцію `import` та функцію `print`.
    Також познайомитеся з термінами «аргумент» і «модуль».
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Змінні

    **Змінна** — це назва, яка посилається на значення.
    Щоб створити змінну, можна записати **інструкцію присвоювання**:
    """)
    return


@app.cell
def _():
    n = 17
    return (n,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Інструкція присвоювання має три частини: назву змінної ліворуч, оператор дорівнює `=` та вираз праворуч.
    У цьому прикладі вираз — ціле число.
    У наступному прикладі виразом буде число з рухомою комою.
    """)
    return


@app.cell
def _():
    pi = 3.141592653589793
    return (pi,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А в наступному прикладі виразом буде рядок.
    """)
    return


@app.cell
def _():
    message = "And now for something completely different"
    return (message,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Після виконання інструкції присвоювання нічого не виводиться.
    Python створює змінну й надає їй значення, але саме присвоювання не має видимого результату.
    Проте створену змінну можна використовувати як вираз.
    Наприклад, так можна показати значення `message`:
    """)
    return


@app.cell
def _(message):
    message
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Змінні також можна використовувати у виразах з арифметичними операторами.
    """)
    return


@app.cell
def _(n):
    n + 25
    return


@app.cell
def _(pi):
    2 * pi
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Змінну можна використовувати й під час виклику функції.
    """)
    return


@app.cell
def _(pi):
    round(pi)
    return


@app.cell
def _(message):
    len(message)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Діаграми стану

    Поширений спосіб зображати змінні на папері — записати назву й провести стрілку до її значення.
    """)
    return


@app.cell
def _(message, n, pi):
    bindings = [
        ("n", repr(n)),
        ("pi", repr(pi)),
        ("message", repr(message)),
    ]
    rows = "".join(
        f'<div style="display:grid;grid-template-columns:8em 2em 1fr;gap:8px;align-items:center;'
        f'margin:6px 0"><code>{name}</code><span>→</span><code>{value}</code></div>'
        for name, value in bindings
    )
    mo.Html(f'<div style="max-width:36em;padding:12px 16px;border:1px solid #78909c;border-radius:4px">{rows}</div>')
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Такий рисунок називають **діаграмою стану**: він показує, у якому стані перебувають змінні (можна уявити це як їхній «стан свідомості»).
    У цій книжці діаграми стану допомагатимуть зображати, як Python зберігає змінні та їхні значення.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Назви змінних

    Назви змінних можуть бути довільної довжини.
    Вони можуть містити літери й цифри, але не можуть починатися з цифри.
    Великі літери дозволені, проте зазвичай у назвах використовують лише малі.

    Єдиний знак пунктуації, дозволений у назві змінної, — підкреслення `_`.
    Його часто використовують у назвах із кількох слів, наприклад `your_name` або `airspeed_of_unladen_swallow`.

    Якщо назвати змінну неправильно, виникне синтаксична помилка.
    Назва `million!` неправильна, бо містить знак пунктуації.
    """)
    return


@app.cell
def _():
    variable_name_error_1 = ""
    try:
        compile("million! = 1000000", "<приклад>", "exec")
    except SyntaxError as error:
        variable_name_error_1 = f"**SyntaxError:** `{error.msg}`"
    mo.md(variable_name_error_1)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Назва `76trombones` неправильна, бо починається з цифри.
    """)
    return


@app.cell
def _():
    variable_name_error_2 = ""
    try:
        compile("76trombones = 'big parade'", "<приклад>", "exec")
    except SyntaxError as error:
        variable_name_error_2 = f"**SyntaxError:** `{error.msg}`"
    mo.md(variable_name_error_2)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Назва `class` також неправильна, хоча причина може бути неочевидною.
    """)
    return


@app.cell
def _():
    variable_name_error_3 = ""
    try:
        compile("class = 'Self-Defence Against Fresh Fruit'", "<приклад>", "exec")
    except SyntaxError as error:
        variable_name_error_3 = f"**SyntaxError:** `{error.msg}`"
    mo.md(variable_name_error_3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `class` — це **ключове слово**, тобто спеціальне слово, яке задає структуру програми.
    Ключові слова не можна використовувати як назви змінних.

    Ось повний список ключових слів Python:

    ```text
    False      await      else       import     pass
    None       break      except     in         raise
    True       class      finally    is         return
    and        continue   for        lambda     try
    as         def        from       nonlocal   while
    assert     del        global     not        with
    async      elif       if         or         yield
    ```
    """)
    return


@app.cell
def _():
    mo.md(r"""
    ```python
    from keyword import kwlist
    ```
    """)
    return


@app.cell
def _():
    len(kwlist)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Вам не потрібно запам'ятовувати цей список. У більшості середовищ розробки ключові слова виділяються іншим кольором; якщо спробувати використати таке слово як назву змінної, ви це помітите.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Інструкція `import`

    Щоб скористатися деякими можливостями Python, їх потрібно **імпортувати**.
    Наприклад, ця інструкція імпортує модуль `math`:

    ```python
    import math
    ```
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    **Модуль** — це набір змінних і функцій. Модуль `math` містить змінну `pi` зі значенням математичної сталої $\pi$. Подивімося на її значення:
    """)
    return


@app.cell
def _():
    math.pi
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб звернутися до змінної з модуля, поставте **оператор крапки** (`.`) між назвою модуля та назвою змінної.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Модуль `math` також містить функції.
    Наприклад, `sqrt` обчислює квадратний корінь.
    """)
    return


@app.cell
def _():
    math.sqrt(25)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `pow` підносить одне число до степеня, заданого другим числом.
    """)
    return


@app.cell
def _():
    math.pow(5, 2)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер ми знаємо два способи піднести число до степеня: функцією `math.pow` або оператором піднесення до степеня `**`.
    Обидва способи правильні, але оператор використовують частіше.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вирази та інструкції

    Досі ми бачили кілька видів виразів.
    Виразом може бути одне значення — ціле число, число з рухомою комою або рядок.
    Вираз також може містити значення, оператори, назви змінних і виклики функцій.
    Ось вираз із кількома такими елементами:
    """)
    return


@app.cell
def _(n):
    19 + n + round(math.pi) * 2
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ми також бачили кілька видів інструкцій.
    **Інструкція** — це частина коду, яка виконує дію, але не має значення.
    Наприклад, інструкція присвоювання створює змінну й надає їй значення, але сама не має значення.

    ```python
    n = 17
    ```
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Так само інструкція `import` імпортує модуль, щоб ми могли користуватися його змінними й функціями, але не має видимого результату.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Обчислення значення виразу називається **обчисленням виразу** (англ. *evaluation*). Запуск інструкції називається **виконанням** (англ. *execution*).
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Функція `print`

    Коли ви обчислюєте вираз, його результат показується на екрані.
    """)
    return


@app.cell
def _(n):
    n + 1
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Але якщо обчислити кілька виразів, буде показано лише значення останнього.
    """)
    return


@app.cell
def _(n):
    n + 2
    n + 3
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб показати кілька значень, скористайтеся функцією `print`.
    """)
    return


@app.cell
def _(n):
    print(n + 2)
    print(n + 3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `print` працює також із числами з рухомою комою та рядками.
    """)
    return


@app.cell
def _():
    print("The value of pi is approximately")
    print(math.pi)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Можна також передати `print` кілька значень, розділивши їх комами.
    """)
    return


@app.cell
def _():
    print("The value of pi is approximately", math.pi)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Зверніть увагу: функція `print` вставляє між значеннями пробіл.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Аргументи

    Під час виклику функції вираз у дужках називають **аргументом**.
    Зазвичай я пояснив би причину такої назви, але тут технічне значення слова майже не пов'язане зі звичайним, тож не пояснюватиму.

    Деякі функції, які ми вже бачили, приймають лише один аргумент, наприклад `int`.
    """)
    return


@app.cell
def _():
    int("101")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Деякі функції приймають два аргументи, наприклад `math.pow`.
    """)
    return


@app.cell
def _():
    math.pow(5, 2)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Деякі функції можуть приймати додаткові аргументи, які не обов'язково задавати. Наприклад, `int` може приймати другий аргумент — основу системи числення.
    """)
    return


@app.cell
def _():
    int("101", 2)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Послідовність цифр `101` у системі з основою 2 відповідає числу 5 у десятковій системі. Функція `round` теж має необов'язковий другий аргумент: кількість десяткових знаків для округлення.
    """)
    return


@app.cell
def _():
    round(math.pi, 3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Деякі функції можуть приймати будь-яку кількість аргументів, наприклад `print`.
    """)
    return


@app.cell
def _():
    print("Any", "number", "of", "arguments")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо передати функції забагато аргументів, виникне `TypeError`.
    """)
    return


@app.cell
def _():
    too_many_arguments = ""
    try:
        float("123.0", 2)
    except TypeError as error:
        too_many_arguments = f"**TypeError:** `{error}`"
    mo.md(too_many_arguments)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо передати замало аргументів, також виникне `TypeError`.
    """)
    return


@app.cell
def _():
    too_few_arguments = ""
    try:
        math.pow(2)
    except TypeError as error:
        too_few_arguments = f"**TypeError:** `{error}`"
    mo.md(too_few_arguments)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `TypeError` виникне й тоді, коли передати аргумент такого типу, з яким функція не вміє працювати.
    """)
    return


@app.cell
def _():
    wrong_argument_type = ""
    try:
        math.sqrt("123")
    except TypeError as error:
        wrong_argument_type = f"**TypeError:** `{error}`"
    mo.md(wrong_argument_type)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Такі перевірки можуть дратувати, коли ви лише починаєте, але вони допомагають знаходити й виправляти помилки.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Коментарі

    Що більшими й складнішими стають програми, то важче їх читати.
    Формальні мови насичені змістом, тому іноді непросто зрозуміти, що робить фрагмент коду і навіщо.

    Через це корисно додавати до програм пояснення природною мовою.
    Такі пояснення називають **коментарями**; вони починаються зі знака `#`.
    """)
    return


@app.cell
def _():
    # кількість секунд у 42 хвилинах і 42 секундах
    seconds = 42 * 60 + 42
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У цьому прикладі коментар розміщений на окремому рядку. Його також можна додати в кінці рядка:
    """)
    return


@app.cell
def _():
    miles = 10 / 1.61  # 10 кілометрів у милях
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Python ігнорує все від `#` до кінця рядка: це не впливає на виконання програми.

    Коментарі найкорисніші, коли пояснюють неочевидні деталі коду.
    Читач зазвичай може зрозуміти, **що** робить код; корисніше пояснити, **чому**.

    Цей коментар повторює код і не додає користі:
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ```python
    v = 8  # присвоїти v значення 8
    ```
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А цей коментар містить корисну інформацію, якої немає в коді:
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ```python
    v = 8  # швидкість у милях за годину
    ```
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Вдалі назви змінних зменшують потребу в коментарях.
    Але довгі назви можуть ускладнити читання складних виразів, тож тут доводиться шукати баланс.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    У програмі можуть виникати три види помилок: синтаксичні, помилки часу виконання та семантичні.
    Щоб швидше знаходити їх, корисно розрізняти ці види.

    - **Синтаксична помилка.** Синтаксис — це структура програми та правила цієї структури.
      Якщо в програмі є синтаксична помилка, Python не запускає її, а відразу показує повідомлення.
    - **Помилка часу виконання.** Якщо синтаксичних помилок немає, програма може почати працювати.
      Але якщо щось піде не так, Python покаже повідомлення й зупиниться.
      Таку помилку також називають **винятком**: вона вказує, що сталося щось незвичне.
    - **Семантична помилка.** Семантика стосується значення.
      За такої помилки програма запускається без повідомлення, але робить не те, що ви задумали.
      Знайти її буває складно: потрібно подивитися на результат і з'ясувати, що саме виконує програма.

    Як ми вже бачили, неправильна назва змінної спричиняє синтаксичну помилку.
    """)
    return


@app.cell
def _():
    syntax_error_example = ""
    try:
        compile("million! = 1000000", "<приклад>", "exec")
    except SyntaxError as error:
        syntax_error_example = f"**SyntaxError:** `{error.msg}`"
    mo.md(syntax_error_example)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо використати оператор із типом, якому він не підходить, це помилка часу виконання.
    """)
    return


@app.cell
def _():
    runtime_error_example = ""
    try:
        "126" / 3
    except TypeError as error:
        runtime_error_example = f"**TypeError:** `{error}`"
    mo.md(runtime_error_example)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Нарешті, розгляньмо семантичну помилку. Припустімо, ми хочемо знайти середнє арифметичне чисел `1` і `3`, але забуваємо про порядок операцій і записуємо так:
    """)
    return


@app.cell
def _():
    1 + 3 / 2
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Під час обчислення цього виразу повідомлення про помилку не з'являється: немає ні синтаксичної помилки, ні помилки часу виконання.
    Але результат не є середнім чисел `1` і `3`, тож програма неправильна.
    Це **семантична помилка**: програма виконується, але не робить того, що задумано.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **змінна:** назва, що посилається на значення;

    **інструкція присвоювання:** інструкція, що надає змінній значення;

    **діаграма стану:** графічне зображення набору змінних і значень, на які вони посилаються;

    **ключове слово:** спеціальне слово, яке визначає структуру програми;

    **інструкція `import`:** інструкція, що завантажує модуль, аби ми могли використовувати його змінні й функції;

    **модуль:** файл із кодом Python, зокрема визначеннями функцій і, можливо, іншими інструкціями;

    **оператор крапки:** оператор `.`, який дає змогу звернутися до функції або змінної іншого модуля, вказавши назву модуля, крапку й назву елемента;

    **обчислювати вираз:** виконувати операції виразу в належному порядку, щоб отримати значення;

    **інструкція:** один або кілька рядків коду, що задають команду чи дію;

    **виконувати інструкцію:** запустити інструкцію та зробити те, що вона задає;

    **аргумент:** значення, передане функції під час виклику;

    **коментар:** текст у програмі, який пояснює її роботу, але не впливає на виконання;

    **помилка часу виконання:** помилка, через яку програма показує повідомлення й завершується;

    **виняток:** помилка, виявлена під час роботи програми;

    **семантична помилка:** помилка, через яку програма робить не те, що потрібно, але не показує повідомлення про помилку.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    У Marimo докладне повідомлення про помилку з'явиться, якщо комірка завершиться помилкою.
    Виконуйте вправи в нових комірках коду.

    ### Запитайте віртуального помічника

    Спробуйте дізнатися у віртуального помічника більше про теми цього розділу.
    Якщо вас цікавлять ключові слова, запитайте: «Чому `class` є ключовим словом?» або «Чому назва змінної не може бути ключовим словом?»

    `int`, `float` і `str` — не ключові слова Python, а назви змінних, що позначають типи; їх можна викликати як функції.
    Технічно можна назвати змінну або функцію одним із цих імен, але робити так не варто.
    Запитайте помічника: «Чому не варто використовувати `int`, `float` і `str` як назви змінних?»

    Також запитайте: «Які вбудовані функції є в Python?»
    Якщо якась із них вас зацікавить, попросіть пояснення.

    У цьому розділі ми імпортували модуль `math` і використовували деякі його змінні та функції.
    Запитайте: «Які змінні й функції є в модулі `math`?» і «Які модулі Python, крім `math`, належать до стандартної бібліотеки?»
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Повторимо пораду з попереднього розділу: вивчаючи нову можливість, навмисно припускайтеся помилок і дивіться, що станеться.

    - Ми бачили, що `n = 17` — правильний запис.
      А що буде з `17 = n`?
    - А що буде з `x = y = 1`?
    - У деяких мовах інструкції завершуються крапкою з комою (`;`).
      Що станеться, якщо поставити її наприкінці інструкції Python?
    - А що станеться, якщо наприкінці інструкції поставити крапку?
    - Що станеться, якщо неправильно написати назву модуля й спробувати імпортувати `maath`?
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Попрактикуйтеся використовувати Python як калькулятор.

    **Частина 1.** Об'єм кулі радіуса $r$ дорівнює $\frac{4}{3} \pi r^3$.
    Який об'єм кулі радіуса 5?
    Створіть змінну `radius`, а результат запишіть у змінну `volume`.
    Покажіть результат.
    Коментарями зазначте, що `radius` вимірюється в сантиметрах, а `volume` — у кубічних сантиметрах.
    """)
    return


@app.cell
def _():
    solution_1 = None
    solution_1
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    **Частина 2.** Тригонометрична тотожність стверджує, що для будь-якого $x$ виконується $(\cos x)^2 + (\sin x)^2 = 1$.
    Перевірмо її для конкретного значення, наприклад $x=42$.

    Створіть змінну `x` із цим значенням.
    Потім за допомогою `math.cos` і `math.sin` обчисліть косинус і синус $x$, а також суму їхніх квадратів.

    Результат має бути близьким до 1.
    Він може бути не рівно 1, бо арифметика з рухомою комою не точна й дає лише наближені результати.
    """)
    return


@app.cell
def _():
    solution_2 = None
    solution_2
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    **Частина 3.** Крім `pi`, модуль `math` визначає змінну `e` — основу натурального логарифма, яку в математиці позначають літерою $e$.
    Якщо ви ще не знаєте, що це за число, запитайте віртуального помічника: «Що таке `math.e`?»
    Обчисліть $e^2$ трьома способами:

    - використайте `math.e` та оператор піднесення до степеня `**`;
    - використайте `math.pow`, щоб піднести `math.e` до степеня 2;
    - використайте `math.exp`, яка приймає значення $x$ і обчислює $e^x$.

    Можливо, останній результат трохи відрізнятиметься від двох попередніх.
    Спробуйте з'ясувати, який результат правильний.
    """)
    return


@app.cell
def _():
    solution_3 = None
    solution_3
    return


@app.cell
def _():
    solution_4 = None
    solution_4
    return


@app.cell
def _():
    solution_5 = None
    solution_5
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
