# Ukrainian translation of Think Python by Allen B. Downey, 3rd edition, by SGo-Go.
# Licensed under CC BY-NC-SA 4.0.
"""Ukrainian translation of Think Python, Chapter 8, adapted for Marimo."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import re
    from io import StringIO
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from urllib.request import urlopen

    import marimo as mo

    word_list_url = "https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt"
    try:
        with urlopen(word_list_url, timeout=4) as response:
            word_list_text = response.read().decode("utf-8")
    except OSError:
        word_list_text = "apple\nclerk\nmower\nspade\ntried\n"

    def open_word_list() -> StringIO:  # noqa: D103
        return StringIO(word_list_text)

    work_directory = TemporaryDirectory()
    dracula_path = Path(work_directory.name) / "pg345.txt"
    cleaned_path = Path(work_directory.name) / "pg345_cleaned.txt"
    replaced_path = Path(work_directory.name) / "pg345_replaced.txt"
    dracula_url = "https://github.com/AllenDowney/ThinkPython/raw/v3/pg345.txt"
    try:
        with urlopen(dracula_url, timeout=4) as response:
            dracula_text = response.read().decode("utf-8")
    except OSError:
        dracula_text = """*** START OF THE PROJECT GUTENBERG EBOOK DRACULA ***
    Dracula
    Jonathan Harker visited the castle.
    Mina Murray wrote about the strange colour and centre of the room.
    Jonathan met Count Dracula.
    *** END OF THE PROJECT GUTENBERG EBOOK DRACULA ***
    """
    dracula_path.write_text(dracula_text, encoding="utf-8")
    monte_cristo_path = Path(work_directory.name) / "pg1184.txt"
    monte_cristo_url = "https://github.com/AllenDowney/ThinkPython/raw/v3/pg1184.txt"
    try:
        with urlopen(monte_cristo_url, timeout=4) as response:
            monte_cristo_text = response.read().decode("utf-8")
    except OSError:
        monte_cristo_text = (
            "*** START OF THE PROJECT GUTENBERG EBOOK ***\n"
            "Pale with fear, he turned pale.\n"
            "Her pallor was remarkable; the word impale is not a match.\n"
            "*** END OF THE PROJECT GUTENBERG EBOOK ***\n"
        )
    monte_cristo_path.write_text(monte_cristo_text, encoding="utf-8")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Рядки й регулярні вирази

    На відміну від цілих чисел, чисел із рухомою комою й булевих значень, рядок є **послідовністю**: він містить кілька значень у певному порядку.
    У цьому розділі навчимося діставати значення з рядків і обробляти їх функціями.

    Також розглянемо регулярні вирази — потужний інструмент для пошуку шаблонів у рядках, а також для пошуку й заміни тексту.
    У вправі застосуємо ці інструменти до гри Wordle.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Рядок як послідовність

    Рядок — це послідовність символів.
    **Символом** може бути літера майже будь-якої абетки, цифра, знак пунктуації або пробільний символ.
    Вибрати символ із рядка можна оператором квадратних дужок.
    Наступна інструкція вибирає символ з індексом `1` у `fruit` і присвоює його змінній `letter`:
    """)
    return


@app.cell
def _():
    fruit = "banana"
    letter = fruit[1]
    return fruit, letter


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Вираз у квадратних дужках називається **індексом**, бо він вказує, який символ послідовності вибрати. Результат може здивувати:
    """)
    return


@app.cell
def _(letter):
    letter
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Літера з індексом `1` — друга літера рядка. Індекс є зсувом від початку: перша літера має індекс `0`.
    """)
    return


@app.cell
def _(fruit):
    fruit[0]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Отже, `'b'` — нульова літера слова `'banana'`. Індекс у дужках може бути змінною:
    """)
    return


@app.cell
def _(fruit):
    index_value = 1
    fruit[index_value]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Або виразом зі змінними й операторами:
    """)
    return


@app.cell
def _(fruit):
    fruit[2]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Значення індексу має бути цілим числом; інакше виникає `TypeError`.
    """)
    return


@app.cell
def _(fruit):
    noninteger_index_error = ""
    try:
        fruit[1.5]
    except TypeError:
        noninteger_index_error = "TypeError: індекс рядка має бути цілим числом"
    mo.md(noninteger_index_error)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Вбудована функція `len` повертає довжину рядка.
    """)
    return


@app.cell
def _(fruit):
    fruit_length = len(fruit)
    fruit_length
    return (fruit_length,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Можна спробувати дістати останню літеру за індексом, рівним довжині рядка:
    """)
    return


@app.cell
def _(fruit, fruit_length):
    out_of_range_index_error = ""
    try:
        fruit[fruit_length]
    except IndexError:
        out_of_range_index_error = "IndexError: індекс виходить за межі рядка"
    mo.md(out_of_range_index_error)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для рядка `'banana'` індекси лежать від `0` до `5`. Щоб отримати останній символ, можна відняти від довжини одиницю:
    """)
    return


@app.cell
def _(fruit, fruit_length):
    fruit[fruit_length - 1]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Є й простіший спосіб: від'ємний індекс рахує від кінця рядка.
    """)
    return


@app.cell
def _(fruit):
    fruit[-1]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Індекс `-1` вибирає останній символ, `-2` — передостанній і так далі.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Зрізи рядків

    Частина рядка називається **зрізом**.
    Вибір зрізу подібний до вибору окремого символу.
    """)
    return


@app.cell
def _(fruit):
    fruit[0:3]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `[n:m]` повертає частину рядка від символу з індексом `n` до символу перед `m`: перша межа включена, друга — ні. Зручніше уявляти індекси між символами.
    """)
    return


@app.cell
def _(fruit):
    fruit[3:6]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Зріз `[3:6]` повертає `ana`; тому `6` дозволено як межу зрізу, хоча це не допустимий індекс символу. Якщо першу межу пропустити, зріз починається від початку рядка.
    """)
    return


@app.cell
def _(fruit):
    fruit[:3]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо пропустити другу межу, зріз триває до кінця рядка:
    """)
    return


@app.cell
def _(fruit):
    fruit[3:]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо перша межа більша або дорівнює другій, результатом буде **порожній рядок**:
    """)
    return


@app.cell
def _(fruit):
    fruit[3:3]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Порожній рядок не містить символів і має довжину `0`. Як гадаєте, що означає `fruit[:]`? Перевірмо.
    """)
    return


@app.cell
def _(fruit):
    fruit[:]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Незмінність рядків

    Може виникнути спокуса використати `[]` зліва у присвоюванні, щоб змінити символ рядка:
    """)
    return


@app.cell
def _():
    greeting = "Hello, world!"
    immutability_error = ""
    try:
        greeting[0] = "J"
    except TypeError:
        immutability_error = "TypeError: символ рядка не можна змінити"
    mo.md(immutability_error)
    return (greeting,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Рядки **незмінні**: змінити вже наявний рядок не можна. Натомість створімо новий рядок на основі старого.
    """)
    return


@app.cell
def _(greeting):
    new_greeting = "J" + greeting[1:]
    new_greeting
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тут нову першу літеру з'єднано зі зрізом `greeting`; початковий рядок не змінився.
    """)
    return


@app.cell
def _(greeting):
    greeting
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Порівняння рядків

    До рядків можна застосовувати оператори порівняння.
    Щоб перевірити рівність двох рядків, використаємо `==`:
    """)
    return


@app.cell
def _():
    word = "banana"
    if word == "banana":
        print("Так, banana.")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Інші оператори порівняння допомагають розташовувати слова за абеткою:
    """)
    return


@app.function
def compare_word(word: str) -> None:  # noqa: D103
    if word < "banana":
        print(word, "стоїть перед banana.")
    elif word > "banana":
        print(word, "стоїть після banana.")
    else:
        print("Так, banana.")


@app.cell
def _():
    compare_word("apple")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Python сортує великі й малі літери не так, як очікує людина: усі великі літери передують малим.
    """)
    return


@app.cell
def _():
    compare_word("Pineapple")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб уникнути цього, перед порівнянням можна привести рядки до стандартного вигляду, наприклад до нижнього регістру.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Методи рядків

    Рядки мають методи для багатьох корисних операцій.
    Метод подібний до функції: він отримує аргументи й повертає значення, але синтаксис відрізняється.
    Метод `upper` повертає новий рядок, у якому всі літери великі.
    Замість `upper(word)` пишуть `word.upper()`.
    """)
    return


@app.cell
def _():
    method_word = "banana"
    uppercase_word = method_word.upper()
    uppercase_word
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор крапки вказує метод `upper` і рядок `method_word`, до якого його застосовано. Порожні дужки означають, що аргументів немає. Виклик методу називається **інвокацією**.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Записування файлів

    Рядкові оператори й методи корисні для читання та записування текстових файлів.
    Розгляньмо текст роману *Dracula* Брема Стокера, доступний у Project Gutenberg.
    """)
    return


@app.cell
def _():
    reader = open(dracula_path, encoding="utf-8")
    first_file_line = reader.readline()
    first_file_line
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У файлі є інформація про книжку й ліцензію перед текстом та після нього. Спеціальні рядки починаються з `'*** '`. Метод `startswith` перевіряє початок рядка.
    """)
    return


@app.function
def is_special_line(line: str) -> bool:  # noqa: D103
    return line.startswith("*** ")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `is_special_line` допоможе пройти рядками файлу й показати лише спеціальні рядки:
    """)
    return


@app.cell
def _():
    for _line in open(dracula_path, encoding="utf-8"):
        if is_special_line(_line):
            print(_line.strip())
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Створімо `pg345_cleaned.txt`, у якому буде лише текст книжки. Відкриємо джерело знову для читання, а новий файл — для запису.
    """)
    return


@app.cell
def _():
    reader_for_cleaning = open(dracula_path, encoding="utf-8")
    writer = open(cleaned_path, "w", encoding="utf-8")
    for _line in reader_for_cleaning:
        if is_special_line(_line):
            break
    first_special_line = _line
    return first_special_line, reader_for_cleaning, writer


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Аргумент `mode` функції `open` визначає режим роботи з файлом: `'w'` означає запис. Якщо файлу немає, його буде створено; якщо є — вміст буде замінено. Інструкція `break` завершує цикл одразу, щойно знайдено перший спеціальний рядок.
    """)
    return


@app.cell
def _(first_special_line):
    first_special_line
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Файловий об'єкт пам'ятає позицію читання, тож наступний цикл продовжиться з цього місця. Він зупиниться на завершальному спеціальному рядку, а звичайні рядки запише у файл.
    """)
    return


@app.cell
def _(reader_for_cleaning, writer):
    for _line in reader_for_cleaning:
        if is_special_line(_line):
            break
        writer.write(_line)
    ending_special_line = _line
    return (ending_special_line,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Після завершення циклу змінна містить другий спеціальний рядок.
    """)
    return


@app.cell
def _(ending_special_line):
    ending_special_line
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Коли читання й запис завершено, закриймо обидва файли методом `close`.
    """)
    return


@app.cell
def _(reader_for_cleaning, writer):
    reader_for_cleaning.close()
    writer.close()
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірмо перші кілька непорожніх рядків створеного файла:
    """)
    return


@app.cell
def _():
    for _line in open(cleaned_path, encoding="utf-8"):
        _line = _line.strip()
        if _line:
            print(_line)
        if _line.endswith("Stoker"):
            break
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `endswith` перевіряє, чи закінчується рядок заданою послідовністю символів.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Пошук і заміна

    В ісландському перекладі *Dracula* 1901 року ім'я персонажа Jonathan замінили на Thomas.
    Щоб зробити таку заміну в англійському тексті, пройдемо книжку, скористаємося методом `replace` і запишемо результат у новий файл.
    Спершу порахуємо рядки очищеної версії.
    """)
    return


@app.cell
def _():
    cleaned_line_count = sum(1 for _line in open(cleaned_path, encoding="utf-8"))
    cleaned_line_count
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `in` перевіряє, чи містить рядок послідовність символів `Jonathan`.
    """)
    return


@app.cell
def _():
    jonathan_lines = sum(1 for _line in open(cleaned_path, encoding="utf-8") if "Jonathan" in _line)
    jonathan_lines
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Кількість рядків не дорівнює кількості появ імені: воно може зустрічатися кілька разів у рядку. Метод `count` рахує входження послідовності.
    """)
    return


@app.cell
def _():
    jonathan_occurrences = sum(_line.count("Jonathan") for _line in open(cleaned_path, encoding="utf-8"))
    jonathan_occurrences
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Тепер замінимо `Jonathan` на `Thomas` і запишемо результат у новий файл:
    """)
    return


@app.cell
def _():
    with open(cleaned_path, encoding="utf-8") as _reader:
        with open(replaced_path, "w", encoding="utf-8") as _writer:
            for _line in _reader:
                _writer.write(_line.replace("Jonathan", "Thomas"))
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Новий файл містить версію роману, у якій Jonathan Harker називається Thomas.
    """)
    return


@app.cell
def _():
    thomas_occurrences = sum(_line.count("Thomas") for _line in open(replaced_path, encoding="utf-8"))
    thomas_occurrences
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Регулярні вирази

    Якщо відома точна послідовність символів, оператор `in` знаходить її, а `replace` замінює.
    **Регулярний вираз** — потужніший інструмент для пошуку шаблонів.
    Для прикладу розгляньмо рядок із романного діалогу:
    """)
    return


@app.cell
def _():
    text = "I am Dracula; and I bid you welcome, Mr. Harker, to my house."
    text
    return (text,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Задамо **шаблон**, який потрібно знайти:
    """)
    return


@app.cell
def _():
    pattern = "Dracula"
    return (pattern,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Модуль `re` містить функції для роботи з регулярними виразами. Функція `search` перевіряє, чи відповідає текст шаблону.
    """)
    return


@app.cell
def _(pattern, text):
    search_result = re.search(pattern, text)
    search_result
    return (search_result,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо шаблон знайдено, `search` повертає об'єкт `Match`. Його атрибут `string` містить текст, у якому виконували пошук.
    """)
    return


@app.cell
def _(search_result):
    search_result.string
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `group` повертає частину тексту, яка відповідає шаблону.
    """)
    return


@app.cell
def _(search_result):
    search_result.group()
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `span` повертає індекси початку й кінця збігу в тексті.
    """)
    return


@app.cell
def _(search_result):
    search_result.span()
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо шаблон відсутній, `search` повертає `None`.
    """)
    return


@app.cell
def _(text):
    missing_result = re.search("Count", text)
    print(missing_result)
    return (missing_result,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Успішність пошуку можна перевірити за тим, чи дорівнює результат `None`.
    """)
    return


@app.cell
def _(missing_result):
    result_is_none = missing_result is None
    result_is_none
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція нижче перебирає рядки книжки, доки не знайде збіг, і повертає об'єкт `Match`.
    """)
    return


@app.function
def find_first(pattern: str) -> re.Match[str] | None:  # noqa: D103
    for _line in open(cleaned_path, encoding="utf-8"):
        result = re.search(pattern, _line)
        if result is not None:
            return result
    return None


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Знайдімо першу згадку персонажа:
    """)
    return


@app.cell
def _():
    harker_result = find_first("Harker")
    harker_result.string if harker_result else "Збігу немає"
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    У цьому прикладі можна було скористатися `in`, але регулярні вирази вміють більше. Вертикальна риска `|` відповідає одному з двох шаблонів. Наприклад, можна шукати `Mina` або `Murray`.
    """)
    return


@app.cell
def _():
    mina_result = find_first("Mina|Murray")
    mina_result.string if mina_result else "Збігу немає"
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ось функція, яка рахує рядки з відповідністю шаблону:
    """)
    return


@app.function
def count_matches(pattern: str) -> int:  # noqa: D103
    match_count = 0
    for _line in open(cleaned_path, encoding="utf-8"):
        if re.search(pattern, _line) is not None:
            match_count += 1
    return match_count


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Порахуємо згадки Mina або Murray:
    """)
    return


@app.cell
def _():
    count_matches("Mina|Murray")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Спеціальний символ `^` відповідає початку рядка, тому можна знайти рядок, який починається з заданого шаблону.
    """)
    return


@app.cell
def _():
    dracula_start = find_first("^Dracula")
    dracula_start.string if dracula_start else "Збігу немає"
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Символ `$` відповідає кінцю рядка. Наприклад, знайдімо рядок, що закінчується на `Harker`, не враховуючи символ нового рядка.
    """)
    return


@app.cell
def _():
    harker_end = find_first("Harker$")
    harker_end.string if harker_end else "Збігу немає"
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Підстановка в рядках

    Брем Стокер народився в Ірландії, а під час публікації *Dracula* 1897 року жив в Англії.
    Отже, у книжці можна очікувати британське написання слів на кшталт `centre` і `colour`.
    Шаблон `cent(er|re)` відповідає `center` або `centre`.
    Дужки обмежують частину шаблону, до якої застосовується `|`.
    """)
    return


@app.cell
def _():
    center_pattern = "cent(er|re)"
    return (center_pattern,)


@app.cell
def _(center_pattern):
    center_match = find_first(center_pattern)
    center_match.string if center_match else "Збігу немає"
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Шаблон `colou?r` використовує спеціальний символ `?`: попередній символ необов'язковий. Отже, він відповідає і `colour`, і `color`.
    """)
    return


@app.cell
def _():
    color_pattern = "colou?r"
    return (color_pattern,)


@app.cell
def _(color_pattern):
    color_match = find_first(color_pattern)
    matched_line = color_match.string if color_match else ""
    matched_line
    return (matched_line,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `re.sub` виконує **підстановку в рядку**: перший аргумент — шаблон, другий — заміна, третій — текст для пошуку.
    """)
    return


@app.cell
def _(matched_line):
    re.sub("colou?r", "color", matched_line)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для підготовки прикладів можна вивести кілька рядків, що відповідають шаблону:
    """)
    return


@app.function
def all_matches(pattern: str) -> list[str]:  # noqa: D103
    matches = []
    for _line in open(cleaned_path, encoding="utf-8"):
        if re.search(pattern, _line):
            matches.append(_line.strip())
    return matches


@app.cell
def _():
    all_matches(r"(?<!\.\s)[A-Z][a-zA-Z]+")[:5]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Читання й записування файлів ускладнює налагодження.
    У Jupyter можна скористатися **командами оболонки**, наприклад `!head` для перших рядків або `!tail` для останніх.
    У цьому Marimo-зошиті ті самі перевірки зроблено засобами Python.
    """)
    return


@app.cell
def _():
    first_lines = []
    for _line in open(cleaned_path, encoding="utf-8"):
        first_lines.append(_line.rstrip())
        if len(first_lines) == 5:
            break
    first_lines
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Команди оболонки `!head` і `!tail` працюють не на всіх операційних системах. Для великих файлів зручно спершу перевірити невелику частину, а потім запускати програму на всьому файлі.
    """)
    return


@app.cell
def _():
    first_ten_lines = []
    for _index, _line in enumerate(open(cleaned_path, encoding="utf-8")):
        if _index == 10:
            break
        first_ten_lines.append(_line)
    first_ten_lines_path = Path(work_directory.name) / "pg345_cleaned_10_lines.txt"
    first_ten_lines_path.write_text("".join(first_ten_lines), encoding="utf-8")
    first_ten_lines_path.name
    return (first_ten_lines_path,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **послідовність:** упорядкована колекція значень, кожне з яких позначається цілим індексом;

    **символ:** елемент рядка, зокрема літера, цифра або знак;

    **індекс:** ціле число для вибору елемента послідовності; у Python відлік починається з `0`;

    **зріз:** частина рядка, задана діапазоном індексів;

    **порожній рядок:** рядок без символів, довжина якого дорівнює `0`;

    **об'єкт:** значення, на яке може посилатися змінна; об'єкт має тип і значення;

    **незмінний:** об'єкт, елементи якого не можна змінити;

    **інвокація:** вираз або його частина, що викликає метод;

    **регулярний вираз:** послідовність символів, яка задає шаблон пошуку;

    **шаблон:** правило, що визначає умови відповідності рядка;

    **підстановка в рядку:** заміна рядка або його частини іншим рядком;

    **команда оболонки:** інструкція мовою оболонки для взаємодії з операційною системою.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    У цьому розділі ми лише почали знайомство з регулярними виразами.
    Запитайте, які спеціальні символи найчастіше використовують у регулярних виразах Python.
    Також попросіть шаблони для номера телефону з десяти цифр і дефісами; адреси з номером і назвою вулиці та суфіксом `ST` або `AVE`; повного імені з поширеним титулом і кількома іменами.
    Складніший запит — регулярний вираз для URL.

    Літера `r` перед лапками позначає **сирий рядок**.
    Запитайте віртуального помічника, що це означає.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Напишіть функцію на кшталт команди `!head`.
    Вона отримує ім'я вхідного файла, кількість рядків і необов'язкове ім'я вихідного файла.
    Якщо третій аргумент дорівнює `None`, рядки потрібно показати, а не записувати у файл.
    Віртуального помічника можна попросити про допомогу, але забороніть йому використовувати `with` і `try`.
    """)
    return


@app.function
def head(input_file: str, line_count: int, output_file: str | None = None) -> None:  # noqa: D103
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірте функцію на цих прикладах:
    """)
    return


@app.cell
def _():
    head(str(cleaned_path), 10)
    return


@app.cell
def _(first_ten_lines_path):
    head(str(cleaned_path), 100, str(first_ten_lines_path))
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Wordle — онлайн-гра, мета якої — вгадати п'ятилітерне слово за шість спроб або менше.
    Кожна спроба має бути словом, а не власною назвою.
    Після спроби стає відомо, які літери є у відповіді та які стоять на правильних позиціях.

    Нехай цільове слово — `MOWER`, а спроба — `TRIED`.
    Літера `E` є у слові й стоїть правильно, `R` є, але стоїть не на тому місці, а `T`, `I` та `D` у слові немає.

    Якщо для спроб `SPADE` і `CLERK` відомо, що `E` є у слові, але не на цих місцях, а решти літер немає, скільки слів зі списку можуть бути відповіддю?
    Напишіть `check_word`, яка перевіряє можливість п'ятилітерного слова за цими підказками.
    """)
    return


@app.function
def check_word(word: str) -> bool:  # noqa: D103
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для реалізації можна використати `uses_any` з попереднього розділу:
    """)
    return


@app.function
def uses_any(word: str, letters: str) -> bool:  # noqa: D103
    for _character in word.lower():
        if _character in letters.lower():
            return True
    return False


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірмо всі п'ятилітерні слова у списку:
    """)
    return


@app.cell
def _():
    possible_wordle_words = []
    for _line in open_word_list():
        _word = _line.strip()
        if len(_word) == 5 and check_word(_word):
            possible_wordle_words.append(_word)
    possible_wordle_words
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Продовження вправи: якщо після спроби `TOTEM` відомо, що `E` усе ще не на правильному місці, але `M` стоїть правильно, скільки варіантів залишається?
    """)
    return


@app.cell
def _():
    remaining_wordle_candidates = None
    remaining_wordle_candidates
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа

    Роман *Граф Монте-Крісто* Александра Дюма вважають класикою.
    Водночас Умберто Еко писав, що в перекладі його вражала повторюваність прикметників, особливо слів про те, що персонажі здригаються або бліднуть.

    Порахуйте рядки з будь-якою формою слова `pale`: `pale`, `pales`, `paled`, `paleness`, а також спорідненим `pallor`.
    Напишіть один регулярний вираз, який охоплює ці форми, але не інші слова на кшталт `impale`.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Початковий текст роману *Граф Монте-Крісто* доступний у Project Gutenberg.
    """)
    return


@app.cell
def _():
    monte_cristo_path.name
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `clean_file` копіює між спеціальними рядками лише текст книжки:
    """)
    return


@app.cell
def _():
    def clean_file(input_file: Path, output_file: Path) -> None:
        reader = open(input_file, encoding="utf-8")
        writer = open(output_file, "w", encoding="utf-8")
        for _line in reader:
            if is_special_line(_line):
                break
        for _line in reader:
            if is_special_line(_line):
                break
            writer.write(_line)
        reader.close()
        writer.close()

    monte_cristo_cleaned = Path(work_directory.name) / "pg1184_cleaned.txt"
    clean_file(monte_cristo_path, monte_cristo_cleaned)
    return


@app.cell
def _():
    pale_pattern = None
    pale_pattern
    return


@app.cell
def _():
    pale_line_count = None
    pale_line_count
    return (pale_line_count,)


@app.cell
def _(pale_line_count):
    pale_line_count
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    В оригінальному підрахунку ці слова з'являються у `223` рядках; перевірте, чи ваш шаблон дає такий результат.
    """)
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
