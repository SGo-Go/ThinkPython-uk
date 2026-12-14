# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
# ruff: noqa: RUF002
"""Ukrainian translation of Think Python, Chapter 9, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    from collections.abc import Callable
    from doctest import run_docstring_examples
    from io import StringIO
    from urllib.request import urlopen

    import marimo as mo

    word_list_url = "https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt"
    try:
        with urlopen(word_list_url, timeout=4) as response:
            word_list_text = response.read().decode("utf-8")
    except OSError:
        word_list_text = "apple\nbanana\nlevel\nnoon\nstop\ntops\ntakes\n"

    def open_word_list() -> StringIO:  # noqa: D103
        return StringIO(word_list_text)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_08.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_10.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Списки

    Список — один із найкорисніших вбудованих типів Python.
    У цьому розділі розглянемо списки та об'єкти, на які можуть посилатися кілька змінних.
    Наприкінці створимо список слів і шукатимемо паліндроми й анаграми.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Список як послідовність

    Як і рядок, **список** є послідовністю значень.
    У рядку значеннями є символи, а у списку можуть бути значення будь-якого типу.
    Значення списку називаються **елементами**.
    Найпростіший спосіб створити список — записати елементи у квадратних дужках.
    """)


@app.cell
def _():
    numbers = [42, 123]
    numbers
    return (numbers,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ось список із трьох рядків:
    """)


@app.cell
def _():
    cheeses = ["Cheddar", "Edam", "Gouda"]
    cheeses
    return (cheeses,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Елементи списку не мусять мати однаковий тип. Тут є рядок, число з рухомою комою, ціле число й інший список:
    """)


@app.cell
def _():
    mixed_list = ["spam", 2.0, 5, [10, 20]]
    mixed_list
    return (mixed_list,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Список усередині списку називається **вкладеним**. Список без елементів — порожній; його створюють записом `[]`.
    """)


@app.cell
def _():
    empty_list = []
    empty_list
    return (empty_list,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `len` повертає довжину списку.
    """)


@app.cell
def _(cheeses):
    len(cheeses)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Довжина порожнього списку дорівнює `0`.
    """)


@app.cell
def _(empty_list):
    len(empty_list)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    На схемі стану змінні `cheeses`, `numbers` і `empty_list` посилаються на окремі об'єкти-списки. Вкладений список є одним елементом зовнішнього списку.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Списки змінні

    Щоб прочитати елемент списку, використаємо оператор квадратних дужок.
    Індекс першого елемента дорівнює `0`.
    """)


@app.cell
def _(cheeses):
    cheeses[0]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    На відміну від рядків, списки **змінні**. Якщо оператор дужок стоїть ліворуч від присвоювання, він визначає елемент, якому присвоюємо нове значення.
    """)


@app.cell
def _(numbers):
    numbers[1] = 17
    numbers


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Другий елемент `numbers`, який раніше дорівнював `123`, тепер дорівнює `17`. Індекси списків працюють так само, як індекси рядків: індексом може бути будь-який цілий вираз; від'ємні індекси рахують від кінця; читання або запис неіснуючого елемента спричиняє `IndexError`. Оператор `in` перевіряє наявність елемента у списку.
    """)


@app.cell
def _(cheeses):
    edam_is_present = "Edam" in cheeses
    edam_is_present


@app.cell
def _(cheeses):
    wensleydale_is_present = "Wensleydale" in cheeses
    wensleydale_is_present


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Вкладений список рахується як один елемент зовнішнього списку:
    """)


@app.cell
def _(mixed_list):
    len(mixed_list)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Число `10` не є елементом `mixed_list`: воно міститься у вкладеному списку.
    """)


@app.cell
def _(mixed_list):
    nested_ten_is_present = 10 in mixed_list
    nested_ten_is_present


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Зрізи списків

    Оператор зрізу працює зі списками так само, як із рядками.
    Наступний приклад вибирає другий і третій елементи списку з чотирьох літер.
    """)


@app.cell
def _():
    letters = ["a", "b", "c", "d"]
    letters[1:3]
    return (letters,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо пропустити перший індекс, зріз починається від початку:
    """)


@app.cell
def _(letters):
    letters[:2]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо пропустити другий індекс, зріз триває до кінця списку:
    """)


@app.cell
def _(letters):
    letters[2:]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо пропустити обидва індекси, отримаємо копію всього списку.
    """)


@app.cell
def _(letters):
    letters[:]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Інший спосіб скопіювати список — скористатися функцією `list`.
    """)


@app.cell
def _(letters):
    list(letters)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оскільки `list` — назва вбудованої функції, не варто використовувати її як ім'я змінної.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Операції зі списками

    Оператор `+` з'єднує списки.
    """)


@app.cell
def _():
    first_numbers = [1, 2]
    second_numbers = [3, 4]
    first_numbers + second_numbers
    return first_numbers, second_numbers


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `*` повторює список задану кількість разів.
    """)


@app.cell
def _():
    ["spam"] * 4


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Інші математичні оператори зі списками не працюють, але вбудована функція `sum` додає елементи.
    """)


@app.cell
def _(first_numbers):
    sum(first_numbers)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функції `min` і `max` знаходять найменше й найбільше значення.
    """)


@app.cell
def _(first_numbers, second_numbers):
    min(first_numbers), max(second_numbers)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Методи списків

    Python надає методи для роботи зі списками.
    Наприклад, `append` додає елемент у кінець списку.
    """)


@app.cell
def _():
    appended_letters = ["a", "b", "c", "d"]
    append_result = appended_letters.append("e")
    append_result, appended_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `extend` отримує список і додає до першого списку всі його елементи:
    """)


@app.cell
def _():
    extended_letters = ["a", "b", "c", "d", "e"]
    extended_letters.extend(["f", "g"])
    extended_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Є два методи вилучення елементів. Якщо відомий індекс елемента, скористаймося `pop`:
    """)


@app.cell
def _():
    popped_letters = ["a", "b", "c"]
    popped_element = popped_letters.pop(1)
    popped_element, popped_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `remove` вилучає вказаний елемент, якщо його індекс невідомий:
    """)


@app.cell
def _():
    removed_letters = ["a", "b", "c"]
    remove_result = removed_letters.remove("b")
    remove_result, removed_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `remove` повертає `None`, але змінює список. Якщо елемента немає у списку, виникає `ValueError`.
    """)


@app.cell
def _():
    remove_error = ""
    try:
        ["a", "b", "c"].remove("d")
    except ValueError:
        remove_error = "ValueError: елемента немає у списку"
    mo.md(remove_error)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Списки й рядки

    Рядок — послідовність символів, а список — послідовність значень.
    Список символів не тотожний рядку.
    Щоб перетворити рядок на список символів, застосуймо функцію `list`.
    """)


@app.cell
def _():
    spam_letters = list("spam")
    spam_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `list` розбиває рядок на окремі символи. Щоб розбити рядок на слова, скористаймося методом `split`:
    """)


@app.cell
def _():
    phrase_words = "pining for the fjords".split()
    phrase_words


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Необов'язковий аргумент **роздільник** задає символи, за якими розбивається рядок. Тут роздільником є дефіс:
    """)


@app.cell
def _():
    hyphenated_words = "ex-parrot".split("-")
    hyphenated_words


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Список рядків можна об'єднати в один рядок методом `join`. Це метод рядка, тому його викликають для роздільника й передають список як аргумент.
    """)


@app.cell
def _():
    space_delimiter = " "
    fjords_phrase = space_delimiter.join(["pining", "for", "the", "fjords"])
    fjords_phrase
    return (fjords_phrase,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тут між словами вставляється пробіл. Щоб з'єднати рядки без пробілів, можна використати порожній рядок `''` як роздільник.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Перебирання списку

    Інструкція `for` перебирає елементи списку.
    """)


@app.cell
def _(cheeses):
    for _cheese in cheeses:
        print(_cheese)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Так само можна перебрати слова, отримані методом `split`:
    """)


@app.cell
def _(fjords_phrase):
    for _word in fjords_phrase.split():
        print(_word)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Цикл `for` для порожнього списку не виконує вкладені інструкції.
    """)


@app.cell
def _():
    for _item in []:
        print("Це не буде надруковано.")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Сортування списків

    Вбудована функція `sorted` сортує елементи послідовності.
    """)


@app.cell
def _():
    scrambled_letters = ["c", "a", "b"]
    sorted(scrambled_letters)
    return (scrambled_letters,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Початковий список не змінюється:
    """)


@app.cell
def _(scrambled_letters):
    scrambled_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `sorted` працює з будь-якими послідовностями, не лише зі списками. Наприклад, можна відсортувати літери рядка:
    """)


@app.cell
def _():
    sorted("letters")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Результат — список. Перетворімо його назад на рядок методом `join`:
    """)


@app.cell
def _():
    sorted_letters_string = "".join(sorted("letters"))
    sorted_letters_string


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    З порожнім рядком як роздільником елементи з'єднуються без додаткових символів.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Об'єкти й значення

    Після таких присвоювань:
    """)


@app.cell
def _():
    string_a = "banana"
    string_b = "banana"
    strings_are_equivalent = string_a == string_b
    strings_are_equivalent
    return string_a, string_b


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ми знаємо, що `string_a` і `string_b` мають однакове значення, але не знаємо, чи посилаються вони на той самий об'єкт. Оператор `is` перевіряє ідентичність об'єктів.
    """)


@app.cell
def _(string_a, string_b):
    strings_are_identical = string_a is string_b
    strings_are_identical


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У цьому прикладі Python може використати один об'єкт рядка. Але створення двох списків дає два об'єкти.
    """)


@app.cell
def _():
    list_a = [1, 2, 3]
    list_b = [1, 2, 3]
    lists_are_identical = list_a is list_b
    lists_are_identical


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ці списки **еквівалентні**, бо мають однакові елементи, але не **ідентичні**, бо це різні об'єкти. Ідентичні об'єкти еквівалентні, але еквівалентні об'єкти не обов'язково ідентичні.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Псевдоніми

    Якщо `a` посилається на об'єкт і виконати `b = a`, обидві змінні посилатимуться на той самий об'єкт.
    """)


@app.cell
def _():
    alias_a = [1, 2, 3]
    alias_b = alias_a
    aliases_are_identical = alias_b is alias_a
    aliases_are_identical
    return alias_a, alias_b


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Зв'язок змінної з об'єктом називається **посиланням**. Об'єкт із кількома посиланнями має кілька імен, тобто є **аліасованим**. Якщо такий змінний об'єкт змінити через одне ім'я, зміни побачимо і через інше.
    """)


@app.cell
def _(alias_a, alias_b):
    alias_b[0] = 5
    alias_a


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Змінна `alias_a` бачить цю зміну. Така поведінка іноді корисна, але може спричинити помилки, тому з мінливими об'єктами краще уникати неочікуваних псевдонімів. Для незмінних об'єктів, наприклад рядків, це зазвичай менш важливо.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Списки як аргументи

    Коли список передають функції, функція отримує посилання на нього.
    Якщо вона змінює список, викликач побачить цю зміну.
    Наприклад, `pop_first` вилучає зі списку перший елемент методом `pop`.
    """)


@app.function
def pop_first(items: list[str]) -> str:  # noqa: D103
    return items.pop(0)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Викличмо цю функцію:
    """)


@app.cell
def _():
    letters_for_pop = ["a", "b", "c"]
    first_popped_letter = pop_first(letters_for_pop)
    first_popped_letter
    return (letters_for_pop,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Повернуто перший елемент, який вилучено зі списку:
    """)


@app.cell
def _(letters_for_pop):
    letters_for_pop


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Параметр `items` і змінна `letters_for_pop` є псевдонімами того самого об'єкта. Передавання посилання на об'єкт функції створює псевдонім; зміни цього об'єкта залишаються після завершення функції.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Створення списку слів

    У попередньому розділі ми багато разів читали файл `words.txt` для пошуку слів із певними властивостями.
    Ефективніше прочитати файл один раз і зберегти слова у списку.
    """)


@app.cell
def _():
    word_list_from_loop = []
    for _line in open_word_list():
        word_list_from_loop.append(_line.strip())
    len(word_list_from_loop)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перед циклом список ініціалізовано як порожній. Кожне виконання `append` додає слово в кінець. У повному списку понад 113 000 слів. Інший спосіб — прочитати весь файл в один рядок.
    """)


@app.cell
def _():
    word_file_text = "".join(open_word_list())
    len(word_file_text)
    return (word_file_text,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `split` розділяє цей рядок на список слів:
    """)


@app.cell
def _(word_file_text):
    word_list_from_split = word_file_text.split()
    len(word_list_from_split)
    return (word_list_from_split,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `in` перевіряє, чи є рядок у списку. Наприклад, `demotic` є у словнику слів:
    """)


@app.cell
def _(word_list_from_split):
    demotic_is_present = "demotic" in word_list_from_split
    demotic_is_present


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А `contrafibularities` у ньому немає:
    """)


@app.cell
def _(word_list_from_split):
    contrafibularities_is_present = "contrafibularities" in word_list_from_split
    contrafibularities_is_present


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Та мушу сказати, що це мене дивує.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Більшість методів списків змінюють аргумент і повертають `None`.
    Методи рядків працюють навпаки: повертають новий рядок і не змінюють початковий.
    """)


@app.cell
def _():
    plumage_word = "plumage!"
    stripped_plumage = plumage_word.strip("!")
    stripped_plumage


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Може виникнути спокуса написати так:
    """)


@app.cell
def _():
    mistaken_list = [1, 2, 3]
    mistaken_list = mistaken_list.remove(3)
    mistaken_list
    return (mistaken_list,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оскільки `remove` змінює список і повертає `None`, наступна операція з `mistaken_list` може завершитися помилкою.
    """)


@app.cell
def _(mistaken_list):
    attribute_error_message = ""
    try:
        mistaken_list.remove(2)
    except AttributeError:
        attribute_error_message = "AttributeError: об'єкт NoneType не має методу remove"
    mo.md(attribute_error_message)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    **Атрибут** об'єкта — це пов'язана з ним змінна або метод. Тут `mistaken_list` має значення `None`, а об'єкт типу `NoneType` не має методу `remove`. Якщо побачите таку помилку, перевірте попередні виклики методів списку.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **список:** об'єкт, що містить послідовність значень;

    **елемент:** одне зі значень списку або іншої послідовності;

    **вкладений список:** список, що є елементом іншого списку;

    **роздільник:** символ або рядок, за яким розбивають рядок;

    **еквівалентні:** мають однакове значення;

    **ідентичні:** є тим самим об'єктом, а отже й еквівалентними;

    **посилання:** зв'язок змінної з її значенням;

    **аліасований:** про об'єкт, на який посилаються кілька змінних;

    **атрибут:** одне з іменованих значень, пов'язаних з об'єктом.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    У цьому розділі згадано слова `contrafibularities` і `anaspeptic`, яких немає в англійській мові.
    Вони пролунали в британському телесеріалі *Blackadder*, сезон 3, серія 2, «Ink and Incapability».
    Спершу ChatGPT 3.5 приписував їх Monty Python, а потім п'єсі Тома Стоппарда *Rosencrantz and Guildenstern Are Dead*.

    Відповіді віртуальних помічників можуть бути неточними, тому перевіряйте їх звичайним пошуком.
    Якщо під час вправи помічник використовує ще не вивчені засоби, попросіть його відповідати в ролі викладача початкового Python і застосовувати лише базові можливості мови.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Два слова є анаграмами, якщо перестановкою літер одного можна утворити інше.
    Наприклад, `tops` — анаграма `stop`.
    Один зі способів перевірити анаграму — відсортувати літери обох слів і порівняти отримані списки.
    Напишіть `is_anagram`, яка повертає `True`, якщо два рядки є анаграмами.
    """)


@app.function
def is_anagram(word1: str, word2: str) -> bool | None:
    """Перевіряє, чи є слова анаграмами.

    >>> is_anagram("tops", "stop")
    True
    >>> is_anagram("skate", "takes")
    True
    >>> is_anagram("tops", "takes")
    False
    >>> is_anagram("skate", "stop")
    False
    """
    return None


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірити функцію можна за допомогою doctest:
    """)


@app.function
def run_doctests(func: Callable[..., object]) -> None:  # noqa: D103
    run_docstring_examples(func, globals(), name=func.__name__)


@app.cell
def _():
    run_doctests(is_anagram)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Використайте функцію та список слів, щоб знайти всі анаграми `takes`.
    """)


@app.cell
def _():
    anagrams_of_takes = None
    anagrams_of_takes


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Вбудована функція `reversed` отримує послідовність, наприклад список або рядок, і повертає об'єкт зі зворотним порядком елементів.
    """)


@app.cell
def _():
    reversed("parrot")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб отримати обернені елементи у списку, можна скористатися `list`:
    """)


@app.cell
def _():
    list(reversed("parrot"))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    А щоб об'єднати їх у рядок — методом `join`:
    """)


@app.cell
def _():
    "".join(reversed("parrot"))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція, яка обертає слово, може виглядати так:
    """)


@app.function
def reverse_word(word: str) -> str:  # noqa: D103
    return "".join(reversed(word))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Паліндром — слово, яке однаково читається в обох напрямках, наприклад `noon` або `rotator`.
    Напишіть `is_palindrome`, яка повертає `True`, якщо рядок є паліндромом, інакше — `False`.
    """)


@app.function
def is_palindrome(word: str) -> bool:
    """Перевіряє, чи є слово паліндромом.

    >>> is_palindrome("bob")
    True
    >>> is_palindrome("alice")
    False
    >>> is_palindrome("a")
    True
    >>> is_palindrome("")
    True
    """
    return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Запустіть doctest для `is_palindrome` і знайдіть паліндроми завдовжки щонайменше сім літер у списку слів.
    """)


@app.cell
def _():
    run_doctests(is_palindrome)


@app.cell
def _(word_list_from_split):
    long_palindromes = [_word for _word in word_list_from_split if len(_word) >= 7 and is_palindrome(_word)]
    long_palindromes


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть `reverse_sentence`, яка отримує рядок із будь-якою кількістю слів, розділених пробілами, і повертає ті самі слова у зворотному порядку.
    Наприклад, `Reverse this sentence` має перетворитися на `Sentence this reverse`.
    Скористайтеся методом `capitalize`, щоб написати перше слово з великої літери, а решту — малими.
    """)


@app.function
def reverse_sentence(input_string: str) -> str | None:
    """Обертає порядок слів і пише перше з великої літери.

    >>> reverse_sentence("Reverse this sentence")
    'Sentence this reverse'
    >>> reverse_sentence("Python")
    'Python'
    >>> reverse_sentence("")
    ''
    >>> reverse_sentence("One for all and all for one")
    'One for all and all for one'
    """
    return None


@app.cell
def _():
    run_doctests(reverse_sentence)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть `total_length`, яка отримує список рядків і повертає сумарну довжину всіх рядків.
    Сумарна довжина слів у `word_list` дорівнює $902{,}728$.
    """)


@app.cell
def _():
    total_length = None
    total_length


@app.cell
def _():
    total_length_of_words = None
    total_length_of_words


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap09.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_08.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_10.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
