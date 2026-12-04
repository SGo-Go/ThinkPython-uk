# Ukrainian translation of Think Python by Allen B. Downey, 3rd edition, by SGo-Go.
# Licensed under CC BY-NC-SA 4.0.
# ruff: noqa: RUF002
"""Ukrainian translation of Think Python, Chapter 11, adapted for Marimo."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    from collections.abc import Callable
    from doctest import run_docstring_examples
    from io import StringIO
    from pprint import pformat
    from urllib.request import urlopen

    import marimo as mo

    word_list_url = "https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt"
    try:
        with urlopen(word_list_url, timeout=4) as response:
            word_list_text = response.read().decode("utf-8")
    except OSError:
        word_list_text = "a\ni\ncheer\nmelon\nnoon\nstop\ntops\n"

    def open_word_list() -> StringIO:  # noqa: D103
        return StringIO(word_list_text)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Кортежі

    У цьому розділі розглянемо ще один вбудований тип — кортеж — і побачимо, як списки, словники й кортежі працюють разом.
    Також вивчимо присвоювання кортежів і пакування та розпакування аргументів змінної довжини.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Кортежі схожі на списки

    Кортеж — це послідовність значень будь-якого типу, до яких звертаються за цілими індексами.
    Важлива відмінність від списків: кортежі незмінні.
    Щоб створити кортеж, достатньо записати значення через кому.
    """)
    return


@app.cell
def _():
    tuple_without_parentheses = "l", "u", "p", "i", "n"
    type(tuple_without_parentheses).__name__
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Хоча це необов'язково, кортежі зазвичай беруть у круглі дужки:
    """)
    return


@app.cell
def _():
    tuple_with_parentheses = ("l", "u", "p", "i", "n")
    type(tuple_with_parentheses).__name__
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб створити кортеж з одним елементом, наприкінці потрібно поставити кому:
    """)
    return


@app.cell
def _():
    one_item_tuple = ("p",)
    one_item_tuple, type(one_item_tuple).__name__
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Одне значення у дужках не є кортежем:
    """)
    return


@app.cell
def _():
    parenthesized_string = "p"
    type(parenthesized_string).__name__
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Інший спосіб створити кортеж — вбудована функція `tuple`. Без аргументів вона створює порожній кортеж.
    """)
    return


@app.cell
def _():
    empty_tuple = tuple()  # noqa: C408
    empty_tuple
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо аргументом є послідовність — рядок, список або кортеж — результат міститиме її елементи:
    """)
    return


@app.cell
def _():
    lupin_tuple = tuple("lupin")
    lupin_tuple
    return (lupin_tuple,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `tuple` — назва вбудованої функції, тому не використовуйте її як ім'я змінної. Більшість операторів списків також працюють із кортежами: квадратні дужки вибирають елемент за індексом.
    """)
    return


@app.cell
def _(lupin_tuple):
    lupin_tuple[0]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор зрізу вибирає діапазон елементів:
    """)
    return


@app.cell
def _(lupin_tuple):
    lupin_tuple[1:3]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `+` з'єднує кортежі:
    """)
    return


@app.cell
def _():
    tuple("lup") + ("i", "n")  # noqa: RUF005
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `*` повторює кортеж задану кількість разів:
    """)
    return


@app.cell
def _():
    tuple("spam") * 2
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `sorted` працює з кортежами, але повертає список:
    """)
    return


@app.cell
def _(lupin_tuple):
    sorted(lupin_tuple)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `reversed` теж працює з кортежами:
    """)
    return


@app.cell
def _(lupin_tuple):
    reversed(lupin_tuple)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Результат `reversed` — спеціальний об'єкт; перетворімо його на кортеж:
    """)
    return


@app.cell
def _(lupin_tuple):
    tuple(reversed(lupin_tuple))
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    На перший погляд кортежі можуть здатися такими самими, як списки.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Але кортежі незмінні

    Якщо спробувати змінити кортеж оператором квадратних дужок, виникне `TypeError`.
    """)
    return


@app.cell
def _(lupin_tuple):
    tuple_assignment_error = ""
    try:
        lupin_tuple[0] = "L"
    except TypeError:
        tuple_assignment_error = "TypeError: кортеж не підтримує зміну елементів"
    mo.md(tuple_assignment_error)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кортежі не мають методів, які змінюють списки, наприклад `append` і `remove`.
    """)
    return


@app.cell
def _(lupin_tuple):
    tuple_method_error = ""
    try:
        lupin_tuple.remove("l")
    except AttributeError:
        tuple_method_error = "AttributeError: у кортежу немає методу remove"
    mo.md(tuple_method_error)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    **Атрибут** — змінна або метод, пов'язаний з об'єктом. Кортежі незмінні, тому гешуються й можуть бути ключами словника. У цьому словнику кортежі є ключами, пов'язаними з цілими числами.
    """)
    return


@app.cell
def _():
    tuple_key_dictionary = {}
    tuple_key_dictionary[1, 2] = 3
    tuple_key_dictionary[3, 4] = 7
    tuple_key_dictionary
    return (tuple_key_dictionary,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кортеж можна передати для пошуку ключа:
    """)
    return


@app.cell
def _(tuple_key_dictionary):
    tuple_key_dictionary[1, 2]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Змінну, що посилається на кортеж, також можна використати як ключ:
    """)
    return


@app.cell
def _(tuple_key_dictionary):
    lookup_tuple = (3, 4)
    tuple_key_dictionary[lookup_tuple]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кортежі можуть бути й значеннями словника:
    """)
    return


@app.cell
def _():
    tuple_value = tuple("abc")
    dictionary_with_tuple_value = {"key": tuple_value}
    dictionary_with_tuple_value
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Присвоювання кортежів

    Ліворуч від присвоювання можна записати кортеж змінних, а праворуч — кортеж значень.
    """)
    return


@app.cell
def _():
    pair_first, pair_second = 1, 2
    pair_first, pair_second
    return pair_first, pair_second


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Значення присвоюються змінним зліва направо. Загальніше, праворуч може бути будь-яка послідовність — рядок, список або кортеж. Наприклад, адресу електронної пошти можна розділити на ім'я користувача й домен:
    """)
    return


@app.cell
def _():
    email_address = "monty@python.org"
    username, domain = email_address.split("@")
    username, domain
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `split` повертає список із двох елементів, які присвоюються змінним. Кількість змінних і значень має збігатися, інакше виникне `ValueError`.
    """)
    return


@app.cell
def _():
    unpacking_error = ""
    try:
        _first, _second = 1, 2, 3
    except ValueError:
        unpacking_error = "ValueError: кількість значень не відповідає кількості змінних"
    mo.md(unpacking_error)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Присвоювання кортежів зручно використовувати для обміну значеннями. За звичайного присвоювання знадобилася б тимчасова змінна:
    """)
    return


@app.cell
def _(pair_first, pair_second):
    temporary_value = pair_first
    swapped_first = pair_second
    swapped_second = temporary_value
    swapped_first, swapped_second
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Те саме можна зробити без тимчасової змінної:
    """)
    return


@app.cell
def _(pair_first, pair_second):
    _swapped_first, _swapped_second = pair_second, pair_first
    swapped_values = (_swapped_first, _swapped_second)
    swapped_values
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Це працює, бо всі вирази праворуч обчислюються до будь-якого присвоювання. Таке розпакування можна застосовувати й у циклі. Для перебору пар ключ–значення у словнику є метод `items`:
    """)
    return


@app.cell
def _():
    number_dictionary = {"one": 1, "two": 2}
    for _item in number_dictionary.items():
        _key, _value = _item
        print(_key, "->", _value)
    return (number_dictionary,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кожен елемент `items` — це кортеж із ключем і відповідним значенням. Цикл можна записати коротше:
    """)
    return


@app.cell
def _(number_dictionary):
    for _key, _value in number_dictionary.items():
        print(_key, "->", _value)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У кожній ітерації ключ і значення одразу присвоюються змінним `_key` та `_value`.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Кортежі як результати функцій

    Формально функція повертає одне значення, але якщо це кортеж, ефект такий самий, як повернення кількох значень.
    Наприклад, `divmod` одночасно обчислює частку й остачу від ділення.
    """)
    return


@app.cell
def _():
    divmod(7, 3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Присвоювання кортежу розподіляє обидва результати між змінними:
    """)
    return


@app.cell
def _():
    quotient, remainder = divmod(7, 3)
    quotient, remainder
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція може повертати кортеж. `min_max` знаходить найбільший і найменший елементи послідовності:
    """)
    return


@app.function
def min_max(values: list[int]) -> tuple[int, int]:  # noqa: D103
    return min(values), max(values)


@app.cell
def _():
    min_max([2, 4, 1, 3])
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Результати можна присвоїти змінним:
    """)
    return


@app.cell
def _():
    low_value, high_value = min_max([2, 4, 1, 3])
    low_value, high_value
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Пакування аргументів

    Функції можуть отримувати змінну кількість аргументів.
    Параметр із символом `*` пакує аргументи у кортеж.
    Наприклад, функція нижче обчислює середнє арифметичне.
    """)
    return


@app.function
def mean(*args: float) -> float:  # noqa: D103
    return sum(args) / len(args)


@app.cell
def _():
    mean(1, 2, 3)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `args` — традиційне ім'я такого параметра. Якщо послідовність значень потрібно передати функції як окремі аргументи, символ `*` розпаковує кортеж. `divmod` очікує рівно два аргументи, тож передавання кортежу як одного аргументу спричиняє помилку.
    """)
    return


@app.cell
def _():
    division_tuple = (7, 3)
    unpacking_type_error = ""
    try:
        divmod(division_tuple)
    except TypeError:
        unpacking_type_error = "TypeError: передано один аргумент замість двох"
    mo.md(unpacking_type_error)
    return (division_tuple,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Після розпакування кортеж стає двома окремими аргументами:
    """)
    return


@app.cell
def _(division_tuple):
    divmod(*division_tuple)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Пакування й розпакування допомагають змінювати поведінку готових функцій. Наприклад, функція нижче вилучає найбільше й найменше значення, а потім обчислює середнє решти.
    """)
    return


@app.function
def trimmed_mean(*args: float) -> float:  # noqa: D103
    low_value = min(args)
    high_value = max(args)
    remaining_values = list(args)
    remaining_values.remove(low_value)
    remaining_values.remove(high_value)
    return mean(*remaining_values)


@app.cell
def _():
    mean(1, 2, 3, 10), trimmed_mean(1, 2, 3, 10)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Такий спосіб обчислення середнього використовують у видах спорту із суб'єктивним суддівством, наприклад у стрибках у воду й гімнастиці, щоб зменшити вплив оцінки, яка відрізняється від інших.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## `zip`

    Кортежі зручно використовувати для паралельного перебору двох послідовностей.
    Припустімо, дві команди зіграли серію з семи ігор, а результати збережено в окремих списках.
    """)
    return


@app.cell
def _():
    team_one_scores = [1, 2, 4, 5, 1, 5, 2]
    team_two_scores = [5, 5, 2, 2, 5, 2, 3]
    return team_one_scores, team_two_scores


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `zip` отримує кілька послідовностей і повертає об'єкт парних значень:
    """)
    return


@app.cell
def _(team_one_scores, team_two_scores):
    zip(team_one_scores, team_two_scores, strict=True)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Об'єкт `zip` можна використати в циклі для паралельного перебору:
    """)
    return


@app.cell
def _(team_one_scores, team_two_scores):
    paired_scores = list(zip(team_one_scores, team_two_scores, strict=True))
    paired_scores
    return (paired_scores,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кожна пара — кортеж рахунків. Порахуємо перемоги першої команди:
    """)
    return


@app.cell
def _(team_one_scores, team_two_scores):
    team_one_wins = 0
    for _team_one, _team_two in zip(team_one_scores, team_two_scores, strict=True):
        if _team_one > _team_two:
            team_one_wins += 1
    team_one_wins
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перша команда виграла лише три гри й програла серію. Щоб отримати список пар, можна застосувати `list` до результату `zip`.
    """)
    return


@app.cell
def _(paired_scores):
    paired_scores[-1]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо є список ключів і список значень, функції `zip` і `dict` створять словник. Побудуймо відповідність між літерами та їхніми позиціями в абетці.
    """)
    return


@app.cell
def _():
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    alphabet_positions = range(len(alphabet))
    letter_positions = dict(zip(alphabet, alphabet_positions, strict=True))
    letter_positions
    return alphabet, letter_positions


@app.cell
def _(letter_positions):
    letter_positions["a"], letter_positions["z"]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Індекс `'a'` дорівнює `0`, а `'z'` — `25`. Для перебору елементів послідовності разом з індексами є функція `enumerate`.
    """)
    return


@app.cell
def _():
    enumerate("abc")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Об'єкт `enumerate` перебирає пари з індексом, що починається з `0`, та елементом послідовності.
    """)
    return


@app.cell
def _():
    enumerated_letters = list(enumerate("abc"))
    enumerated_letters
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Порівняння й сортування

    Оператори порівняння працюють із кортежами й іншими послідовностями.
    Для кортежів спершу порівнюються перші елементи; якщо вони однакові, порівняння переходить до наступних.
    """)
    return


@app.cell
def _():
    comparison_result = (0, 1, 2) < (0, 3, 4)
    comparison_result
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Пізніші елементи не розглядаються, якщо вже знайдено відмінність:
    """)
    return


@app.cell
def _():
    later_comparison_result = (0, 1, 2_000_000) < (0, 3, 4)
    later_comparison_result
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Це корисно для сортування списку кортежів. Щоб знайти найчастішу літеру, порахуймо появи кожної літери у слові.
    """)
    return


@app.function
def value_counts(text: str) -> dict[str, int]:  # noqa: D103
    counts: dict[str, int] = {}
    for _character in text:
        if _character not in counts:
            counts[_character] = 1
        else:
            counts[_character] += 1
    return counts


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Порахуємо літери у рядку `'banana'`:
    """)
    return


@app.cell
def _():
    banana_letter_counts = value_counts("banana")
    banana_letter_counts
    return (banana_letter_counts,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Отримаємо пари ключ–значення словника:
    """)
    return


@app.cell
def _(banana_letter_counts):
    count_items = list(banana_letter_counts.items())
    count_items
    return (count_items,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `dict_items` поводиться як послідовність кортежів, тому пари можна відсортувати за ключем:
    """)
    return


@app.cell
def _(count_items):
    sorted(count_items)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    За замовчуванням сортування використовує перший елемент кортежу, а другий — для розв'язання нічиїх. Щоб сортувати за кількістю, передамо функцію, яка повертає другий елемент.
    """)
    return


@app.function
def second_element(pair: tuple[str, int]) -> int:  # noqa: D103
    return pair[1]


@app.cell
def _(count_items):
    items_by_count = sorted(count_items, key=second_element)
    items_by_count
    return (items_by_count,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Аргумент `key` задає **ключ сортування**. Найчастіша літера опиниться в кінці списку:
    """)
    return


@app.cell
def _(items_by_count):
    items_by_count[-1]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо потрібен лише найбільший елемент, сортувати весь список необов'язково: `max` також отримує аргумент `key`.
    """)
    return


@app.cell
def _(count_items):
    max(count_items, key=second_element)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Так само `min` знайде елемент із найменшою кількістю.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Інвертування словника

    Якщо значення словника не унікальні, інвертований словник має пов'язувати кожне значення зі списком відповідних ключів.
    Порахуємо літери у слові `parrot`.
    """)
    return


@app.cell
def _():
    parrot_letter_counts = value_counts("parrot")
    parrot_letter_counts
    return (parrot_letter_counts,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для цього прикладу інверсія має бути `{1: ['p', 'a', 'o', 't'], 2: ['r']}`. Функція нижче створює новий словник, де значеннями є списки ключів початкового словника.
    """)
    return


@app.function
def invert_dict(mapping: dict[str, int]) -> dict[int, list[str]]:  # noqa: D103
    inverse: dict[int, list[str]] = {}
    for _key, _value in mapping.items():
        if _value not in inverse:
            inverse[_value] = [_key]
        else:
            inverse[_value].append(_key)
    return inverse


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Цикл проходить парами ключ–значення. Якщо значення ще не є ключем нового словника, створюється список з одним елементом; інакше ключ додається до наявного списку.
    """)
    return


@app.cell
def _(parrot_letter_counts):
    inverted_parrot_counts = invert_dict(parrot_letter_counts)
    inverted_parrot_counts
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Це перший приклад, де значеннями словника є списки.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Списки, словники й кортежі — це **структури даних**.
    Складені структури, наприклад список кортежів або словник із кортежами-ключами й списками-значеннями, корисні, але помилки можуть виникати через неправильний тип, розмір або будову даних.
    Щоб перевірити структуру, покажімо тип і форматоване представлення значень стандартними засобами Python.
    """)
    return


@app.cell
def _():
    simple_data = [1, 2, 3]
    pformat(simple_data)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Приклад списку списків:
    """)
    return


@app.cell
def _():
    nested_data = [[1, 2], [3, 4], [5, 6]]
    pformat(nested_data)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо типи елементів різні, перевірмо і типи, і відформатовані значення:
    """)
    return


@app.cell
def _():
    mixed_data = [1, 2, 3, 4.0, "5", "6", [7], [8], 9]
    mixed_data_summary = {
        "type": type(mixed_data).__name__,
        "element_types": [type(_item).__name__ for _item in mixed_data],
    }
    mixed_data_summary
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Список кортежів:
    """)
    return


@app.cell
def _():
    zipped_data = list(zip([1, 2, 3], "abc", strict=True))
    zipped_data
    return (zipped_data,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Словник із трьома парами, де цілі числа відповідають рядкам:
    """)
    return


@app.cell
def _(zipped_data):
    zipped_dictionary = dict(zipped_data)
    zipped_dictionary
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для налагодження складених даних часто достатньо переглянути типи, розміри й форматований вміст.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **пакування:** збирання кількох аргументів у кортеж;

    **розпакування:** передавання кортежу або іншої послідовності як кількох аргументів;

    **об'єкт `zip`:** результат виклику `zip`, який перебирає послідовність кортежів;

    **об'єкт `enumerate`:** результат виклику `enumerate`, який перебирає пари індексів і елементів;

    **ключ сортування:** значення або результат функції, за яким сортуються елементи;

    **структура даних:** колекція значень, організована для ефективного виконання певних операцій.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    Вправи цього розділу можуть бути складнішими за попередні, тож можна звернутися до віртуального помічника й уточнювати запити, якщо перша відповідь неправильна.
    Складну задачу корисно розбивати на частини й просити помічника написати та перевірити прості функції окремо.
    Підказки про структури даних та алгоритми можна використати як частину запиту.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Кортеж може бути ключем словника, якщо всі його елементи гешовані.
    Якщо кортеж містить змінне значення, наприклад список, він теж не гешується.
    У прикладі нижче кортеж містить два списки цілих чисел.
    """)
    return


@app.cell
def _():
    first_mutable_list = [1, 2, 3]
    second_mutable_list = [4, 5]
    tuple_with_lists = (first_mutable_list, second_mutable_list)
    tuple_with_lists
    return (tuple_with_lists,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Додайте `6` у кінець другого списку в `tuple_with_lists`, а потім спробуйте створити словник, де цей кортеж є ключем. Переконайтеся, що виникає `TypeError`.
    """)
    return


@app.cell
def _(tuple_with_lists):
    tuple_with_lists[1].append(6)
    unhashable_tuple_key_error = ""
    try:
        {tuple_with_lists: "цей кортеж містить два списки"}
    except TypeError:
        unhashable_tuple_key_error = "TypeError: кортеж містить негешовані списки"
    tuple_with_lists, unhashable_tuple_key_error
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Запитайте віртуального помічника, чи всі кортежі Python завжди гешуються.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Раніше ми створили відповідність між кожною літерою й її індексом в абетці.
    Наприклад, індекс `'a'` дорівнює `0`, а літері з індексом `1` відповідає `'b'`.
    """)
    return


@app.cell
def _(alphabet, letter_positions):
    letter_positions["a"], alphabet[1]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Шифр Цезаря зсуває кожну літеру на сталу кількість позицій в абетці та переходить на початок після `'z'`. Напишіть `shift_word(word, n)`, яка повертає зашифрований рядок. Використайте остачу від ділення, цикл, список літер і `join`. Перевірте, що `cheer` зі зсувом `7` дає `jolly`, а `melon` зі зсувом `16` — `cubed`.
    """)
    return


@app.function
def shift_word(word: str, amount: int) -> str | None:
    """Зсуває літери слова на задану кількість позицій."""
    return None


@app.cell
def _():
    shift_word("cheer", 7), shift_word("melon", 16)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Doctest можна використати для перевірки функції:
    """)
    return


@app.function
def run_doctests(func: Callable[..., object]) -> None:  # noqa: D103
    run_docstring_examples(func, globals(), name=func.__name__)


@app.cell
def _():
    run_doctests(shift_word)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть `most_frequent_letters(text)`, яка виводить літери у порядку спадання частоти.
    Для сортування можна використати `reversed` разом із `sorted` або параметр `reverse=True`.
    """)
    return


@app.function
def most_frequent_letters(text: str) -> None:
    """Print letters in descending order of frequency."""
    pass


@app.cell
def _():
    most_frequent_letters("brontosaurus")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    За бажанням порівняйте частоти літер із текстом *Dracula*. Текст завантажується з Project Gutenberg; якщо мережа недоступна, використайте невеликий локальний приклад.
    """)
    return


@app.cell
def _():
    dracula_text = "*** START OF THE PROJECT GUTENBERG EBOOK ***\nCount Dracula spoke softly.\n*** END OF THE PROJECT GUTENBERG EBOOK ***\n"
    dracula_text
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Створіть програму, яка друкує всі групи слів-анаграм зі списку.
    Для кожного слова відсортуйте літери й з'єднайте їх назад у рядок.
    Побудуйте словник від відсортованих рядків до списків відповідних слів.
    """)
    return


@app.cell
def _():
    anagram_groups = None
    anagram_groups
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Коли словник груп анаграм буде побудовано, відсортуйте пари за довжиною списку, щоб знайти найбільші групи.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть `word_distance(word1, word2)`, яка рахує кількість позицій, у яких два слова однакової довжини відрізняються.
    Підказка: перебирайте відповідні літери за допомогою `zip`.
    """)
    return


@app.function
def word_distance(word1: str, word2: str) -> int | None:
    """Рахує кількість позицій, у яких два слова відрізняються."""
    return None


@app.cell
def _():
    run_doctests(word_distance)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    **Метатеза** — перестановка двох літер.
    Знайдіть усі пари слів, одне з яких можна перетворити на інше обміном двох літер, наприклад `converse` і `conserve`.
    Слова такої пари мають бути анаграмами.
    """)
    return


@app.cell
def _():
    metathesis_pairs = None
    metathesis_pairs
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Бонусна вправа

    Знайдіть найдовше англійське слово, з якого можна послідовно вилучати по одній літері, щоразу отримуючи інше слово.
    Літери можна забирати з будь-якого місця, але не можна переставляти.
    Приклад: `sprite` → `spite` → `spit` → `pit` → `it` → `i`.

    Можна написати функцію для обчислення всіх слів, утворених вилученням однієї літери.
    Рекурсивно слово є скорочуваним, якщо скорочуваним є хоча б один його нащадок.
    Додайте до словника односимвольні слова `a`, `i` та порожній рядок, а для швидкодії зберігайте вже перевірені результати.
    """)
    return


@app.cell
def _():
    reducible_words = None
    reducible_words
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
