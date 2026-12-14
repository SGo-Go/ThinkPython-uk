# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
# ruff: noqa: RUF002
"""Ukrainian translation of Think Python, Chapter 7, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    from doctest import run_docstring_examples
    from io import StringIO
    from urllib.request import urlopen

    import marimo as mo

    WORD_LIST_URL = "https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt"
    try:
        with urlopen(WORD_LIST_URL, timeout=4) as response:
            word_list_text = response.read().decode("utf-8")
    except OSError:
        word_list_text = "aa\naah\naahed\naahing\naahs\naal\naalii\naaliis\naals\naargh\n"

    def open_word_list() -> StringIO:
        """Повертає новий файловий потік зі списком слів."""
        return StringIO(word_list_text)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_06.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_08.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Ітерація та пошук

    У 1939 році Ернест Вінсент Райт опублікував роман *Gadsby* обсягом 50 000 слів, у якому немає літери «e».
    Оскільки «e» — найчастіша літера англійської мови, навіть кілька слів без неї дібрати непросто.
    Щоб відчути складність, у цьому розділі обчислимо частку англійських слів, що містять хоча б одну «e».

    Для цього використаємо цикли `for` для проходу літерами рядка й словами у файлі, а також оновлюватимемо лічильники.
    Оператор `in` допоможе перевірити, чи є літера у слові, а відповідний шаблон програмування називається **лінійним пошуком**.
    Наприкінці застосуємо ці інструменти до головоломки «Spelling Bee».
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Цикли й рядки

    У третьому розділі ми бачили цикл `for` із функцією `range`, який виводить послідовність чисел.
    """)


@app.cell
def _():
    for _number in range(3):
        print(_number, end=" ")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Аргумент `end` вказує `print` ставити після кожного числа пробіл замість переходу на новий рядок. Цикл `for` може перебирати й літери рядка.
    """)


@app.cell
def _():
    for _character in "Gadsby":
        print(_character, end=" ")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Змінну `i` замінено на `character`, щоб її назва краще описувала значення. Змінну, визначену в заголовку циклу `for`, називають **змінною циклу**. Тепер перевіримо, чи містить слово літеру «e».
    """)


@app.cell
def _():
    for _character in "Gadsby":
        if _character == "E" or _character == "e":
            print('У цьому слові є "e"')


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Спершу перенесімо цей цикл у функцію.
    """)


@app.function
def has_e_print() -> None:
    for character in "Gadsby":
        if character == "E" or character == "e":
            print('У цьому слові є "e"')


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Зробімо її чистою функцією: вона має повертати `True`, якщо слово містить «e», інакше — `False`.
    """)


@app.function
def has_e_fixed_word() -> bool:
    for character in "Gadsby":
        if character == "E" or character == "e":
            return True
    return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Узагальнимо функцію, передаючи слово параметром.
    """)


@app.function
def has_e(word: str) -> bool:
    for character in word:
        if character == "E" or character == "e":
            return True
    return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер перевірмо її:
    """)


@app.cell
def _():
    has_e("Gadsby")


@app.cell
def _():
    has_e("Emma")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Читання списку слів

    Щоб порахувати, скільки слів містить «e», потрібен список слів.
    В оригінальному прикладі це приблизно 114 000 слів, придатних для кросвордів і словесних ігор.
    Список походить із проєкту Moby й поширюється у суспільному надбанні.

    Зошит завантажує його за наявності мережі; якщо завантажити не вдається, використовується короткий вбудований список для демонстрації файлових методів.
    """)


@app.cell
def _():
    file_object = open_word_list()
    return (file_object,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `readline` файлового об'єкта читає символи до нового рядка й повертає їх як рядок:
    """)


@app.cell
def _(file_object):
    file_object.readline()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `readline` — це **метод**, тобто функція, пов'язана з об'єктом. Його викликають через ім'я об'єкта, крапку й ім'я методу. Першим словом у списку зазвичай є `aa` — різновид лави. Послідовність `\n` позначає символ нового рядка. Файловий об'єкт запам'ятовує свою позицію, тому наступний виклик повертає наступне слово.
    """)


@app.cell
def _(file_object):
    next_line = file_object.readline()
    next_line
    return (next_line,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб прибрати символ нового рядка наприкінці слова, скористаймося методом рядка `strip`.
    """)


@app.cell
def _(next_line):
    stripped_word = next_line.strip()
    stripped_word


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `strip` прибирає пробільні символи, зокрема пробіли, табуляції й нові рядки, з початку та кінця рядка. Файловий об'єкт можна перебирати циклом `for`; нижче показано перші п'ять слів, щоб не виводити весь великий список.
    """)


@app.cell
def _():
    for index, line in enumerate(open_word_list()):
        if index == 5:
            break
        print(line.strip())


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер, коли ми вміємо читати список слів, можна навчитися рахувати їх. Для цього потрібно оновлювати змінні.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Оновлення змінних

    Змінній дозволено присвоювати значення кілька разів.
    Нове присвоювання змушує її посилатися на нове значення замість старого.
    Спочатку створімо змінну:
    """)


@app.cell
def _():
    x_initial = 5
    x_initial


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А тепер змінимо її значення:
    """)


@app.cell
def _():
    x_reassigned = 7
    x_reassigned


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Пунктирна стрілка на діаграмі стану показувала б, що `x` більше не посилається на `5`, а суцільна — що тепер вона посилається на `7`. Поширений тип присвоювання — **оновлення**, коли нове значення змінної залежить від старого.
    """)


@app.cell
def _():
    x_before_update = 7
    return (x_before_update,)


@app.cell
def _(x_before_update):
    x_after_update = x_before_update + 1
    x_after_update


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Інструкція бере поточне значення `x`, додає одиницю й присвоює результат назад у `x`. Якщо оновити неіснуючу змінну, виникне помилка: Python спершу обчислює праву частину присвоювання.
    """)


@app.cell
def _(z):
    uninitialized_error = ""
    try:
        _ = z + 1
    except NameError:
        uninitialized_error = "NameError: спершу змінну `z` потрібно ініціалізувати"
    mo.md(uninitialized_error)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перш ніж оновлювати змінну, її потрібно **ініціалізувати** простим присвоюванням.
    """)


@app.cell
def _():
    z_initialized = 0
    z_initialized += 1
    z_initialized
    return (z_initialized,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Збільшення значення називається **інкрементом**, а зменшення — **декрементом**. Для поширених операцій Python має **оператори доповненого присвоювання**, наприклад `+=`.
    """)


@app.cell
def _(z_initialized):
    z_incremented = z_initialized + 2
    z_incremented


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для інших арифметичних операцій є подібні оператори, зокрема `-=` і `*=`.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Цикли й лічильники

    Наступна програма рахує кількість слів у списку.
    """)


@app.cell
def _():
    total_words = 0
    for _line in open_word_list():
        _word = _line.strip()
        total_words += 1
    total_words


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Спершу `total_words` дорівнює нулю. На кожній ітерації значення збільшується на одиницю, тому після завершення циклу воно містить загальну кількість слів.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Змінну, яка рахує кількість появ певної події, називають **лічильником**. Додаймо другий лічильник для слів, що містять «e».
    """)


@app.cell
def _():
    word_count = 0
    e_word_count = 0
    for _line in open_word_list():
        _word = _line.strip()
        word_count += 1
        if has_e(_word):
            e_word_count += 1
    return e_word_count, word_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Скільки слів містять «e»?
    """)


@app.cell
def _(e_word_count):
    e_word_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Який відсоток від загальної кількості слів містить цю літеру?
    """)


@app.cell
def _(e_word_count, word_count):
    e_word_count / word_count * 100 if word_count else 0


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тож зрозуміло, чому важко написати книжку, не вживаючи таких слів.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Оператор in

    Функція `has_e`, яку ми написали, складніша, ніж потрібно.
    Оператор `in` перевіряє, чи міститься символ у рядку.
    """)


@app.cell
def _():
    example_word = "Gadsby"
    contains_e = "e" in example_word
    contains_e
    return (example_word,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер `has_e` можна переписати так:
    """)


@app.function
def has_e_membership_verbose(word: str) -> bool:
    if "E" in word or "e" in word:
        return True
    else:
        return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оскільки умова `if` уже має булеве значення, можна повернути його безпосередньо.
    """)


@app.function
def has_e_membership(word: str) -> bool:
    return "E" in word or "e" in word


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ще коротший варіант використовує метод `lower`, який перетворює літери на малі.
    """)


@app.cell
def _(example_word):
    example_word.lower()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `lower` створює новий рядок, не змінюючи початковий.
    """)


@app.cell
def _(example_word):
    example_word


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Використаймо `lower` у `has_e`.
    """)


@app.function
def has_e_lowercase(word: str) -> bool:
    return "e" in word.lower()


@app.cell
def _():
    has_e_lowercase("Gadsby")


@app.cell
def _():
    has_e_lowercase("Emma")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Пошук

    На основі спрощеної `has_e` напишімо загальнішу функцію `uses_any`.
    Вона отримує слово й рядок літер, повертаючи `True`, якщо слово містить хоча б одну з них, і `False` в іншому разі.
    """)


@app.function
def uses_any(word: str, letters: str) -> bool:
    for character in word.lower():
        if character in letters.lower():
            return True
    return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У цьому прикладі результат буде `True`:
    """)


@app.cell
def _():
    uses_any("banana", "aeiou")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А тут результат буде `False`:
    """)


@app.cell
def _():
    uses_any("apple", "xyz")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `uses_any` перетворює слово й рядок літер на малі, тому працює з будь-яким регістром.
    """)


@app.cell
def _():
    uses_any("Banana", "AEIOU")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `uses_any` перебирає літери слова по одній і перевіряє, чи є кожна в рядку літер. Знайшовши збіг, функція одразу повертає `True`. Якщо перебір завершився без збігів, повертається `False`. Цей шаблон називається **лінійним пошуком**.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Doctest

    У четвертому розділі ми використовували docstring, щоб пояснити функцію.
    Docstring можна використовувати й для тестування.
    Ось версія `uses_any` із прикладами тестів:
    """)


@app.function
def uses_any_documented(word: str, letters: str) -> bool:
    """Перевіряє, чи містить слово хоча б одну з літер.

    >>> uses_any_documented("banana", "aeiou")
    True
    >>> uses_any_documented("apple", "xyz")
    False
    """
    for character in word.lower():
        if character in letters.lower():
            return True
    return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кожен тест починається з `>>>` — підказки, за якою в інтерактивному середовищі вводять команду. Наступний рядок показує очікуване значення. Для запуску прикладів імпортуємо `run_docstring_examples` і створимо зручну обгортку.
    """)


@app.function
def run_doctests(function: object) -> None:
    run_docstring_examples(function, globals(), name=function.__name__)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тут використовуються `globals` і `__name__`; їхнє призначення поки можна не розглядати. Запустімо тести для `uses_any_documented`:
    """)


@app.cell
def _():
    run_doctests(uses_any_documented)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `run_doctests` знаходить приклади в docstring і виконує їх. Якщо результат відповідає очікуваному, тест **проходить**; інакше — **не проходить**. Коли всі тести успішні, функція нічого не виводить. Ось неправильна версія `uses_any` для порівняння.
    """)


@app.function
def uses_any_incorrect(word: str, letters: str) -> bool:
    """Перевіряє, чи містить слово хоча б одну з літер.

    >>> uses_any_incorrect("banana", "aeiou")
    True
    >>> uses_any_incorrect("apple", "xyz")
    False
    """
    for character in word.lower():
        if character in letters.lower():
            return True
        else:
            return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Запустімо doctest для неправильної версії:
    """)


@app.cell
def _():
    run_doctests(uses_any_incorrect)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Звіт показує приклад, який не пройшов, очікуване значення й фактичний результат. Якщо причина помилки незрозуміла, можна дослідити її у вправах.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **змінна циклу:** змінна, визначена в заголовку циклу `for`;

    **файловий об'єкт:** об'єкт відкритого файлу, який пам'ятає, які частини вже прочитано або записано;

    **метод:** функція, пов'язана з об'єктом і викликана через оператор крапки;

    **оновлення:** присвоювання нового значення змінній, яка вже існує;

    **ініціалізувати:** створити змінну й задати їй початкове значення;

    **інкремент:** збільшити значення змінної;

    **декремент:** зменшити значення змінної;

    **лічильник:** змінна для підрахунку, зазвичай ініціалізована нулем;

    **лінійний пошук:** перебір послідовності елементів до знаходження потрібного;

    **тест пройшов:** результат виконаного тесту відповідає очікуваному;

    **тест не пройшов:** результат виконаного тесту не відповідає очікуваному.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    У `uses_any` перша інструкція `return` розташована всередині циклу, а друга — поза ним.
    Поширена помилка — розмістити обидві інструкції всередині циклу, як у наступній функції:
    """)


@app.function
def uses_any_wrong(word: str, letters: str) -> bool:
    for character in word.lower():
        if character in letters.lower():
            return True
        else:
            return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Запитайте віртуального помічника, що не так із цією версією.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть функцію `uses_none`, яка отримує слово й рядок заборонених літер та повертає `True`, якщо слово не містить жодної з них.
    Заповніть функцію так, щоб вона проходила наведені doctest-приклади, і додайте ще принаймні один.
    """)


@app.function
def uses_none(word: str, forbidden: str) -> bool | None:
    """Перевіряє, чи уникає слово заборонених літер.

    >>> uses_none("banana", "xyz")
    True
    >>> uses_none("apple", "efg")
    False
    """
    return None


@app.cell
def _():
    run_doctests(uses_none)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть `uses_only(word, available)`, яка повертає `True`, якщо слово складається лише з літер, перелічених у `available`.
    Заповніть початковий варіант функції й додайте ще один doctest.
    """)


@app.function
def uses_only(word: str, available: str) -> bool | None:
    """Перевіряє, чи використовує слово лише доступні літери.

    >>> uses_only("banana", "ban")
    True
    >>> uses_only("apple", "apl")
    False
    """
    return None


@app.cell
def _():
    run_doctests(uses_only)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть `uses_all(word, required)`, яка повертає `True`, якщо слово містить кожну з обов'язкових літер хоча б раз.
    Заповніть початковий варіант функції й додайте ще один doctest.
    """)


@app.function
def uses_all(word: str, required: str) -> bool | None:
    """Перевіряє, чи слово містить усі потрібні літери.

    >>> uses_all("banana", "ban")
    True
    >>> uses_all("apple", "api")
    False
    """
    return None


@app.cell
def _():
    run_doctests(uses_all)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Головоломка *Spelling Bee* від *The New York Times* просить знайти якомога більше слів із семи літер, одна з яких обов'язкова.
    Слово має містити принаймні чотири літери.
    Наприклад, для `ACDLORT` з обов'язковою `R` підходить `color`, але не `told` (немає `R`) і не `rat` (лише три літери).
    Літери можна повторювати, тому `ratatat` підходить.

    Напишіть `check_word(word, available, required)`, яка перевіряє слово.
    Скористайтеся попередніми функціями й перевірте її doctest-прикладами.
    """)


@app.function
def check_word(word: str, available: str, required: str) -> bool:
    """Перевіряє, чи слово відповідає правилам головоломки.

    >>> check_word("color", "ACDLORT", "R")
    True
    >>> check_word("ratatat", "ACDLORT", "R")
    True
    >>> check_word("rat", "ACDLORT", "R")
    False
    >>> check_word("told", "ACDLORT", "R")
    False
    >>> check_word("bee", "ACDLORT", "R")
    False
    """
    return False


@app.cell
def _():
    run_doctests(check_word)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    За правилами «Spelling Bee»:

    - Слова з чотирьох літер дають одне очко.
    - Довші слова дають по одному очку за кожну літеру.
    - У кожній головоломці є принаймні один **панграм**, що використовує всі сім літер; він дає ще сім очок.

    Напишіть `word_score(word, available)`, яка обчислює кількість очок для допустимого слова.
    """)


@app.function
def word_score(word: str, available: str) -> int:
    """Обчислює кількість очок за допустиме слово.

    >>> word_score("card", "ACDLORT")
    1
    >>> word_score("color", "ACDLORT")
    5
    >>> word_score("cartload", "ACDLORT")
    15
    """
    return 0


@app.cell
def _():
    run_doctests(word_score)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Коли функції проходитимуть усі тести, скористайтеся циклом нижче, щоб переглянути список слів і підсумувати очки. Поки вправи залишено як початкові шаблони, тому результат буде неповним.
    """)


@app.cell
def _():
    available_letters = "ACDLORT"
    required_letter = "R"
    spelling_bee_total = 0
    accepted_words = []
    for _line in open_word_list():
        candidate = _line.strip()
        if check_word(candidate, available_letters, required_letter):
            score = word_score(candidate, available_letters)
            spelling_bee_total += score
            accepted_words.append((candidate, score))
    accepted_words[:20], spelling_bee_total


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Введіть поточні літери на сторінці [Spelling Bee](https://www.nytimes.com/puzzles/spelling-bee); центральна літера обов'язкова. Автор знайшов набір із сумарним результатом 5820 очок. Спробуйте перевершити його, пам'ятаючи про реалістичні межі пошуку.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Попередні функції мають багато спільного; іноді одну можна написати через іншу.
    Якщо слово не містить жодної забороненої літери, це означає, що воно не містить жодної з них.
    Спробуйте записати `uses_none` за допомогою `uses_any`.
    """)


@app.function
def uses_none_from_any(word: str, forbidden: str) -> bool:
    """Перевіряє, чи слово уникає заборонених літер, використовуючи uses_any."""
    return not uses_any(word, forbidden)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Також є подібність між `uses_only` і `uses_all`. Якщо працює `uses_only`, спробуйте реалізувати через неї `uses_all`.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Якщо застрягли, запитайте віртуального помічника, як використати `uses_only(word, letters)` для створення `uses_all(word, letters)`, яка перевіряє наявність усіх літер з урахуванням повторень.
    Перевірте відповідь за допомогою `run_doctests`.
    """)


@app.cell
def _():
    uses_all_from_only = None
    uses_all_from_only


@app.cell
def _():
    run_doctests(uses_all)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Спробуйте написати `uses_all` на основі `uses_any`.
    Попросіть віртуального помічника пояснити, як це зробити, і обов'язково перевірте результат.
    """)


@app.function
def uses_all_from_any(word: str, required: str) -> bool:
    """Перевіряє кожну обов'язкову літеру через uses_any."""
    for character in required:
        if not uses_any(word, character):
            return False
    return True


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У прикладі від віртуального помічника використано кілька викликів `uses_any`:
    """)


@app.function
def uses_all_assistant_example(word: str, required: str) -> bool:
    """Перевіряє, чи є в слові всі символи з required."""
    for character in required:
        if not uses_any(word, character):
            return False
    return True


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap07.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_06.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_08.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
