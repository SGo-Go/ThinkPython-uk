# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
# ruff: noqa: RUF002
"""Ukrainian translation of Think Python, Chapter 10, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    from collections.abc import Hashable, Iterable
    from doctest import run_docstring_examples
    from io import StringIO
    from time import perf_counter
    from urllib.request import urlopen

    import marimo as mo

    word_list_url = "https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt"
    try:
        with urlopen(word_list_url, timeout=4) as response:
            word_list_text = response.read().decode("utf-8")
    except OSError:
        word_list_text = "desserts\nstressed\nlevel\nnoon\nrotator\nstress\n"

    def open_word_list() -> StringIO:  # noqa: D103
        return StringIO(word_list_text)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_09.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_11.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Словники

    У цьому розділі розглянемо вбудований тип **словник** — одну з найкорисніших можливостей Python і основу багатьох ефективних алгоритмів.
    За допомогою словників порахуємо унікальні слова книжки та кількість появ кожного слова.
    У вправах застосуємо словники до головоломок зі словами.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник — це відображення

    **Словник** подібний до списку, але загальніший.
    Індекс списку має бути цілим числом, а ключем словника може бути майже будь-який тип.
    Наприклад, створімо список числівників:
    """)


@app.cell
def _():
    number_words = ["zero", "one", "two"]
    number_words
    return (number_words,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ціле число дає змогу отримати відповідне слово:
    """)


@app.cell
def _(number_words):
    number_words[1]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Але як отримати відповідне число за словом? Список цього не дозволяє, зате словник — так. Почнімо з порожнього словника `numbers`.
    """)


@app.cell
def _():
    empty_numbers = {}
    empty_numbers
    return (empty_numbers,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Фігурні дужки `{}` позначають порожній словник. Щоб додати елемент, скористаємося квадратними дужками.
    """)


@app.cell
def _(empty_numbers):
    numbers_with_zero = dict(empty_numbers)
    numbers_with_zero["zero"] = 0
    numbers_with_zero
    return (numbers_with_zero,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Присвоювання додає **елемент** — зв'язок між **ключем** і **значенням**. Тут ключем є рядок `'zero'`, а значенням — ціле число `0`. У відображенні їх розділяє двокрапка `:`.
    """)


@app.cell
def _(numbers_with_zero):
    numbers_with_zero


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Так само можна додати решту елементів:
    """)


@app.cell
def _(numbers_with_zero):
    numbers_to_two = dict(numbers_with_zero)
    numbers_to_two["one"] = 1
    numbers_to_two["two"] = 2
    numbers_to_two
    return (numbers_to_two,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер словник містить три елементи. Щоб отримати значення за ключем, використаємо оператор квадратних дужок.
    """)


@app.cell
def _(numbers_to_two):
    numbers_to_two["two"]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо ключа немає у словнику, виникає `KeyError`.
    """)


@app.cell
def _(numbers_to_two):
    numbers_to_two["three"]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `len` повертає кількість елементів словника.
    """)


@app.cell
def _(numbers_to_two):
    len(numbers_to_two)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У математичній термінології словник задає **відображення** від ключів до значень: кожне слово-числівник відповідає певному числу. На схемі стану ключі словника пов'язані зі значеннями.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Словник можна уявити як поле з написом `dict`, у якому лежать пари ключ–значення. Стрічки біля ключів вказують, що це рядки, а не назви змінних.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Створення словників

    У попередньому розділі ми створили порожній словник і додавали елементи по одному.
    Можна створити весь словник одразу:
    """)


@app.cell
def _():
    number_dictionary = {"zero": 0, "one": 1, "two": 2}
    number_dictionary
    return (number_dictionary,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кожен елемент складається з ключа й значення, розділених двокрапкою. Елементи розділено комами й узято у фігурні дужки. Порожній словник можна створити функцією `dict`.
    """)


@app.cell
def _():
    empty_mapping = dict()  # noqa: C408
    empty_mapping


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `dict` також створює копію словника:
    """)


@app.cell
def _(number_dictionary):
    copied_numbers = dict(number_dictionary)
    copied_numbers


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Копію часто створюють перед операціями, які змінюють словник.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Оператор `in`

    Для словника оператор `in` перевіряє, чи є значення **ключем**.
    """)


@app.cell
def _(number_dictionary):
    one_is_key = "one" in number_dictionary
    one_is_key


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `in` не перевіряє, чи є значенням словника певний об'єкт.
    """)


@app.cell
def _(number_dictionary):
    one_is_value_without_values = 1 in number_dictionary
    one_is_value_without_values


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб перевірити наявність значення, скористаймося методом `values`, а потім оператором `in`.
    """)


@app.cell
def _(number_dictionary):
    one_is_value = 1 in number_dictionary.values()
    one_is_value


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Елементи словника Python зберігаються у **геш-таблиці**. Завдяки такій організації оператор `in` для словника зазвичай потребує приблизно однакового часу незалежно від кількості елементів. Це дає змогу створювати ефективні алгоритми.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб порівняти пошук у списку й словнику, завантажмо список слів.
    """)


@app.cell
def _():
    reverse_word_list = [_line.strip() for _line in open_word_list()]
    len(reverse_word_list)
    return (reverse_word_list,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Знайдемо пари слів, одне з яких є оберненням іншого, наприклад `stressed` і `desserts`. Ось функція `reverse_word` з попереднього розділу:
    """)


@app.function
def reverse_word(word: str) -> str:  # noqa: D103
    return "".join(reversed(word))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Наступна функція перебирає слова, обертає кожне й перевіряє, чи є обернене слово у списку.
    """)


@app.function
def too_slow(words: list[str]) -> int:  # noqa: D103
    reverse_count = 0
    for _word in words:
        if reverse_word(_word) in words:
            reverse_count += 1
    return reverse_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Цей алгоритм може бути дуже повільним: для кожного слова оператор `in` шукає збіг у списку з початку. У вихідному зошиті повільний запуск залишено вимкненим, щоб не чекати на квадратичне число порівнянь.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Jupyter має магічну команду `%time` для вимірювання тривалості, але вона не є частиною Python і працює не в усіх середовищах. У Marimo виміряємо швидкий варіант через `perf_counter`.
    """)


@app.cell
def _(reverse_word_list):
    squared_word_count = len(reverse_word_list) ** 2
    squared_word_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оскільки пошук у списку стоїть усередині циклу, кількість порівнянь приблизно дорівнює квадрату кількості слів — для повного списку це майже 13 мільярдів.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Замінимо список словником, де кожне слово є ключем. Значення `1` тут довільне: для перевірки нам важлива наявність ключа.
    """)


@app.cell
def _(reverse_word_list):
    reverse_word_dictionary = {}
    for _word in reverse_word_list:
        reverse_word_dictionary[_word] = 1
    len(reverse_word_dictionary)
    return (reverse_word_dictionary,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ця версія використовує словник замість списку:
    """)


@app.function
def much_faster(words: dict[str, int]) -> int:  # noqa: D103
    reverse_count = 0
    for _word in words:
        if reverse_word(_word) in words:
            reverse_count += 1
    return reverse_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Пошук ключа у словнику майже не залежить від кількості елементів. Порівняймо час роботи швидшого алгоритму:
    """)


@app.cell
def _(reverse_word_dictionary):
    fast_search_start = perf_counter()
    reversed_word_pair_count = much_faster(reverse_word_dictionary)
    fast_search_seconds = perf_counter() - fast_search_start
    reversed_word_pair_count, fast_search_seconds


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Лічильники

    Припустімо, потрібно порахувати, скільки разів кожна літера з'являється у рядку.
    Для цього зручно використати словник.
    Почнімо з порожнього словника:
    """)


@app.cell
def _():
    empty_letter_counts = {}
    empty_letter_counts
    return (empty_letter_counts,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Коли вперше бачимо літеру `'a'`, додаємо її до словника зі значенням `1`:
    """)


@app.cell
def _(empty_letter_counts):
    first_a_counts = dict(empty_letter_counts)
    first_a_counts["a"] = 1
    first_a_counts
    return (first_a_counts,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Значення `1` означає, що літеру побачили один раз. Коли та сама літера трапляється знову, лічильник збільшується:
    """)


@app.cell
def _(first_a_counts):
    second_a_counts = dict(first_a_counts)
    second_a_counts["a"] += 1
    second_a_counts


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер значення для `'a'` дорівнює `2`. Функція нижче рахує входження кожного елемента у послідовності.
    """)


@app.function
def value_counts(sequence: Iterable[Hashable]) -> dict[Hashable, int]:  # noqa: D103
    counts: dict[Hashable, int] = {}
    for item in sequence:
        if item not in counts:
            counts[item] = 1
        else:
            counts[item] += 1
    return counts


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Порахуємо літери у слові `brontosaurus`:
    """)


@app.cell
def _():
    brontosaurus_counts = value_counts("brontosaurus")
    brontosaurus_counts


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У результаті ключами є літери, а значеннями — кількості їхніх появ.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Цикли й словники

    Цикл `for` для словника перебирає його ключі.
    Порахуємо літери у слові `banana`:
    """)


@app.cell
def _():
    banana_counts = value_counts("banana")
    banana_counts
    return (banana_counts,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Цикл виведе ключі — літери слова:
    """)


@app.cell
def _(banana_counts):
    for _key in banana_counts:
        print(_key)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб вивести значення, скористаймося методом `values`:
    """)


@app.cell
def _(banana_counts):
    for _value in banana_counts.values():
        print(_value)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб вивести ключі та значення, перебираймо ключі й діставаймо відповідні значення:
    """)


@app.cell
def _(banana_counts):
    for _key in banana_counts:
        _value = banana_counts[_key]
        print(_key, _value)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У наступному розділі розглянемо коротший спосіб зробити те саме.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Списки й словники

    Список можна зберігати у словнику як значення.
    Наприклад, цей словник пов'язує число `4` зі списком чотирьох літер:
    """)


@app.cell
def _():
    list_as_value = {4: ["r", "o", "u", "s"]}
    list_as_value


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Але список не можна використати як ключ словника, бо ключі мають бути **гешованими**.
    """)


@app.cell
def _():
    invalid_key_dictionary = {}
    invalid_key_dictionary[list("abcd")] = 4


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    **Геш** — функція, що отримує значення й повертає ціле число. Словник використовує це число, щоб зберігати й шукати ключі. Ключ має бути незмінним, аби його геш не змінювався. Тому списки та словники не можуть бути ключами, хоча можуть бути значеннями.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Накопичення списку

    Часто програма перебирає список або словник і водночас будує інший список.
    Зберімо всі паліндроми зі словника слів.
    """)


@app.function
def is_palindrome(word: str) -> bool:  # noqa: D103
    return reverse_word(word) == word


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Підрахуймо кількість паліндромів:
    """)


@app.cell
def _(reverse_word_dictionary):
    palindrome_count = 0
    for _word in reverse_word_dictionary:
        if is_palindrome(_word):
            palindrome_count += 1
    palindrome_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перед циклом `palindrome_count` дорівнює `0`; для кожного паліндрому значення збільшується. За таким самим шаблоном можна зібрати всі паліндроми у список.
    """)


@app.cell
def _(reverse_word_dictionary):
    palindromes = []
    for _word in reverse_word_dictionary:
        if is_palindrome(_word):
            palindromes.append(_word)
    palindromes[:10]
    return (palindromes,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Список `palindromes` є **акумулятором** — змінною, яка збирає дані під час обчислення. Відфільтруймо з нього слова завдовжки щонайменше сім літер.
    """)


@app.cell
def _(palindromes):
    long_palindrome_list = []
    for _word in palindromes:
        if len(_word) >= 7:
            long_palindrome_list.append(_word)
    long_palindrome_list


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перебирання послідовності з вибором одних елементів і пропуском інших називається **фільтруванням**.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Мемоізація

    Функція `fibonacci` з шостого розділу працює дедалі довше зі збільшенням аргументу.
    Ось її рекурсивна версія:
    """)


@app.function
def fibonacci(number: int) -> int:  # noqa: D103
    if number == 0:
        return 0
    if number == 1:
        return 1
    return fibonacci(number - 1) + fibonacci(number - 2)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Час виконання зростає швидко. Граф викликів для `fibonacci(4)` показав би, як функція багато разів обчислює однакові підзадачі. Порахуйте, скільки разів викликаються `fibonacci(0)` і `fibonacci(1)`.
    """)


@app.cell
def _():
    fibonacci_four = fibonacci(4)
    fibonacci_four


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Одне рішення — зберігати вже обчислені значення у словнику. Збережене для повторного використання значення називається **мемо**. Ось версія Fibonacci з мемоізацією:
    """)


@app.function
def fibonacci_memo(number: int, known_values: dict[int, int]) -> int:  # noqa: D103
    if number in known_values:
        return known_values[number]
    result = fibonacci_memo(number - 1, known_values) + fibonacci_memo(number - 2, known_values)
    known_values[number] = result
    return result


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Словник `known_values` спочатку містить два відомі значення: `0` відповідає `0`, а `1` — `1`. Для кожного виклику спершу перевіряємо словник; якщо відповіді немає, обчислюємо її, зберігаємо й повертаємо.
    """)


@app.cell
def _():
    memoized_forty = fibonacci_memo(40, {0: 0, 1: 1})
    memoized_forty


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    В оригінальному зошиті порівнюють вимірювання `fibonacci(40)` і `fibonacci_memo(40)`. Повільний виклик без мемоізації тут не запускаємо, щоб зошит залишався придатним до виконання.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Для великих наборів даних ручна перевірка виводу стає незручною.
    Допоможуть такі прийоми:

    1. Зменште вхідні дані: почніть із кількох рядків або найменшого прикладу, що відтворює помилку; потім поступово збільшуйте обсяг.

    2. Перевіряйте зведення й типи: замість усього набору виводьте кількість елементів, суму або тип значення.

    3. Пишіть самоперевірки: перевіряйте, чи результат лежить у допустимих межах, або порівнюйте результати двох незалежних обчислень. Це перевірки здорового глузду й узгодженості.

    4. Форматуйте вивід: модуль `pprint` зручніше показує вбудовані типи даних. Час, витрачений на такі допоміжні засоби, може зменшити час налагодження.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **словник:** об'єкт із парами ключ–значення, які також називають елементами;

    **елемент:** пара ключ–значення у словнику;

    **ключ:** об'єкт, що стоїть у першій частині пари словника;

    **значення:** об'єкт у другій частині пари словника;

    **відображення:** зв'язок, у якому кожному елементу однієї множини відповідає елемент іншої;

    **геш-таблиця:** структура пар ключ–значення, що дає змогу ефективно шукати значення за ключем;

    **гешований:** незмінні типи, як-от цілі числа, числа з рухомою комою й рядки, є гешованими; списки та словники — ні;

    **геш-функція:** функція, що обчислює ціле число для пошуку ключа у геш-таблиці;

    **акумулятор:** змінна, яка збирає результат у циклі;

    **фільтрування:** перебирання послідовності з вибором або пропуском елементів;

    **граф викликів:** схема кадрів функцій під час виконання та переходів від функції до викликаної нею;

    **мемо:** обчислене значення, збережене для уникнення повторних обчислень.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    Запитайте, чому ключі словника мають бути гешованими.
    Для ефективної перевірки наявності слів у попередньому прикладі можна було використати множину.
    Запитайте, як створити множину рядків зі списку й перевірити, чи є в ній певний рядок.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Метод словника `get` отримує ключ і значення за замовчуванням.
    Якщо ключ є, `get` повертає відповідне значення, інакше — значення за замовчуванням.
    Наприклад, функція `value_counts` рахує появи літер у рядку:
    """)


@app.cell
def _():
    exercise_letter_counts = value_counts("brontosaurus")
    exercise_letter_counts
    return (exercise_letter_counts,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для літери, що є у слові, `get` повертає кількість її появ:
    """)


@app.cell
def _(exercise_letter_counts):
    exercise_b_count = exercise_letter_counts.get("b", 0)
    exercise_b_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для літери, якої немає у слові, повертається значення за замовчуванням `0`:
    """)


@app.cell
def _(exercise_letter_counts):
    exercise_c_count = exercise_letter_counts.get("c", 0)
    exercise_c_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перепишіть `value_counts` коротше за допомогою `get`, без інструкції `if`.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Яке найдовше слово ви можете пригадати, у якому кожна літера зустрічається лише один раз?
    Перевірмо, чи можна знайти слово довше за `unpredictably`.
    Напишіть `has_duplicates`, яка отримує послідовність і повертає `True`, якщо якийсь елемент повторюється.
    """)


@app.function
def has_duplicates(sequence: Iterable[Hashable]) -> bool | None:
    """Перевіряє, чи повторюється елемент у послідовності.

    >>> has_duplicates("banana")
    True
    >>> has_duplicates("ambidextrously")
    False
    >>> has_duplicates([1, 2, 2])
    True
    >>> has_duplicates([1, 2, 3])
    False
    """
    return None


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірити функцію можна doctest:
    """)


@app.cell
def _(Callable):
    def run_duplicate_doctests(func: Callable[..., object]) -> None:
        run_docstring_examples(func, globals(), name=func.__name__)

    return (run_duplicate_doctests,)


@app.cell
def _(run_duplicate_doctests):
    run_duplicate_doctests(has_duplicates)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Цей цикл знаходить довгі слова без повторних літер:
    """)


@app.cell
def _(reverse_word_list):
    words_without_repeated_letters = [
        _word for _word in reverse_word_list if len(_word) > 12 and not has_duplicates(_word)
    ]
    words_without_repeated_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть `find_repeats`, яка отримує словник лічильників на кшталт результату `value_counts` і повертає список ключів зі значеннями більшими за `1`.
    """)


@app.function
def find_repeats(counter: dict[Hashable, int]) -> list[Hashable]:
    """Повертає ключі, значення яких більші за одиницю."""
    return []


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірмо функцію на лічильнику літер слова `banana`:
    """)


@app.cell
def _():
    banana_counts_for_exercise = value_counts("banana")
    banana_counts_for_exercise
    return (banana_counts_for_exercise,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Очікуваний результат — `['a', 'n']`.
    """)


@app.cell
def _(banana_counts_for_exercise):
    repeated_banana_letters = find_repeats(banana_counts_for_exercise)
    repeated_banana_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Інший приклад починається зі списку чисел. Очікуваний результат — `[1, 2]`.
    """)


@app.cell
def _():
    repeated_numbers = find_repeats(value_counts([1, 2, 3, 2, 1]))
    repeated_numbers


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Нехай `value_counts` обчислено для двох слів і збережено у двох словниках.
    Напишіть `add_counters`, яка отримує два таких словники й повертає новий словник із сумарною кількістю кожного елемента.
    Є кілька способів розв'язати цю задачу; після першого рішення пошукайте інші.
    """)


@app.cell
def _():
    first_word_counts = value_counts("brontosaurus")
    second_word_counts = value_counts("apatosaurus")
    first_word_counts, second_word_counts


@app.cell
def _():
    combined_counts = None
    combined_counts


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Слово є **взаємоплетеним**, якщо його можна розділити на два слова, вибираючи літери почергово.
    Наприклад, `schooled` розділяється на `shoe` і `cold`.

    Зріз із трьома компонентами задає початок, кінець і крок.
    У зрізі `word[0:None:2]` ми починаємо з першої літери, йдемо до кінця й пропускаємо по одній літері.
    Кінець `None` можна опустити.
    """)


@app.cell
def _():
    interlocking_example = "schooled"
    first_interlocking_part = interlocking_example[0:None:2]
    first_interlocking_part
    return (interlocking_example,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Другу частину отримаємо, почавши з другої літери:
    """)


@app.cell
def _(interlocking_example):
    second_interlocking_part = interlocking_example[1::2]
    second_interlocking_part


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Напишіть `is_interlocking`, яка перевіряє, чи можна розділити слово на дві взаємоплетені частини.
    """)


@app.function
def is_interlocking(word: str) -> bool | None:  # noqa: D103
    return None


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Цикл нижче шукає взаємоплетені слова завдовжки щонайменше вісім літер:
    """)


@app.cell
def _(reverse_word_list):
    interlocking_words = []
    for _word in reverse_word_list:
        if len(_word) >= 8 and is_interlocking(_word):
            _first = _word[0::2]
            _second = _word[1::2]
            interlocking_words.append((_word, _first, _second))
    interlocking_words


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap10.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_09.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_11.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
