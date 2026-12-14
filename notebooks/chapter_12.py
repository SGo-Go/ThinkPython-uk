# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
"""Ukrainian translation of Think Python, Chapter 12, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import random
    import unicodedata
    from urllib.request import urlopen

    import marimo as mo

    book_url = "https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/pg43.txt"
    fallback_book_text = """The quiet doctor walked through the quiet street.
    The street was dark, and the doctor carried a small lantern.
    A quiet night followed the doctor, while the city slept.
    The doctor returned to the house, and the house was quiet."""
    try:
        with urlopen(book_url, timeout=4) as response:
            source_book_text = response.read().decode("utf-8")
    except OSError, UnicodeError:
        source_book_text = fallback_book_text

    def extract_book_body(source: str) -> str:  # noqa: D103
        lines = source.splitlines()
        body: list[str] = []
        inside_book = False
        for line in lines:
            if line.startswith("*** START OF"):
                inside_book = True
                continue
            if inside_book and line.startswith("*** END OF"):
                break
            if inside_book:
                body.append(line)
        return "\n".join(body) if body else source

    book_text = extract_book_body(source_book_text)
    punctuation_marks = "".join(
        dict.fromkeys(character for character in book_text if unicodedata.category(character).startswith("P"))
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_11.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_13.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Аналіз і генерування тексту

    У цьому розділі розглянемо текст як послідовність слів, використовуючи словники для підрахунку частот і пошуку переходів між словами.
    Почнемо з очищення тексту, а потім побудуємо просту модель, яка генерує нові послідовності.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Підготовка тексту

    Для прикладів використано текст *The Strange Case of Dr Jekyll and Mr Hyde* з Project Gutenberg.
    Завантаження має короткий тайм-аут, а в разі недоступності мережі використовується вбудований приклад.
    Текст після меж книжки відокремлюється від службових рядків.
    """)


@app.cell
def _():
    book_preview = "\n".join(book_text.splitlines()[:8])
    book_preview


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Спершу порахуймо різні слова без очищення. Знаки пунктуації та різний регістр поки що вважатимуться окремими варіантами.
    """)


@app.function
def split_line(line: str) -> list[str]:  # noqa: D103
    return line.replace("—", " ").split()


@app.cell
def _():
    raw_words = [word for line in book_text.splitlines() for word in split_line(line)]
    raw_unique_words = dict.fromkeys(raw_words)
    len(raw_unique_words)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Функція `split_line` також замінює довге тире пробілом, щоб слова з обох боків розділялися.
    """)


@app.cell
def _():
    split_line("coolness—frightened")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Очищення слів

    Модуль `unicodedata` дає змогу визначити категорію символу.
    Категорії, що починаються з `P`, позначають пунктуацію.
    """)


@app.cell
def _():
    unicodedata.category("A"), unicodedata.category(".")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Зберемо знаки пунктуації, які є в тексті, та використаємо `strip`, щоб вилучити їх з країв слова.
    """)


@app.cell
def _():
    punctuation_marks


@app.function
def clean_word(word: str) -> str:  # noqa: D103
    return word.strip(punctuation_marks).lower()


@app.cell
def _():
    cleaned_examples = [clean_word("“Behold!”"), clean_word("pocket-handkerchief")]
    cleaned_examples


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Внутрішній дефіс залишається, а регістр нормалізується. Тепер порахуймо всі появи кожного очищеного слова.
    """)


@app.function
def count_words(words: list[str]) -> dict[str, int]:  # noqa: D103
    counts: dict[str, int] = {}
    for word in words:
        if word not in counts:
            counts[word] = 1
        else:
            counts[word] += 1
    return counts


@app.cell
def _():
    cleaned_words = [clean_word(word) for line in book_text.splitlines() for word in split_line(line)]
    word_counter = count_words(cleaned_words)
    len(word_counter), sorted(word_counter, key=len)[-5:]
    return cleaned_words, word_counter


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Пари словник–частота можна сортувати за другим елементом, щоб показати найуживаніші слова.
    """)


@app.function
def second_element(item: tuple[str, int]) -> int:  # noqa: D103
    return item[1]


@app.function
def print_most_common(counts: dict[str, int], limit: int = 5) -> list[tuple[str, int]]:  # noqa: D103
    common_items = sorted(counts.items(), key=second_element, reverse=True)[:limit]
    for word, frequency in common_items:
        print(f"{frequency}\t{word}")
    return common_items


@app.cell
def _(word_counter):
    print_most_common(word_counter)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Значення `5` у параметрі `limit` є типовим. Виклик із другим аргументом замінює це значення.
    """)


@app.cell
def _(word_counter):
    print_most_common(word_counter, 3)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Параметри без типових значень мають стояти перед параметрами з типовими значеннями.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Віднімання словників

    Щоб знайти слова, яких немає у словнику допустимих слів, побудуймо новий словник лише з ключів, яких бракує в другому словнику.
    Для відтворюваного прикладу використаємо невеликий локальний словник.
    """)


@app.cell
def _(word_counter):
    valid_words = dict.fromkeys(["the", "a", "and", "doctor", "street", "quiet", "house", "night", "city"])
    word_difference = {word: frequency for word, frequency in word_counter.items() if word not in valid_words}
    word_difference
    return (word_difference,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Для ймовірних помилок цікавіші слова, що трапилися лише один раз:
    """)


@app.cell
def _(word_difference):
    singleton_words = [word for word, frequency in word_difference.items() if frequency == 1]
    singleton_words[-5:]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Псевдовипадкові числа

    Псевдовипадковий генератор створює послідовність, яка виглядає випадковою, хоча визначається початковим станом.
    Фіксований початковий стан допомагає відтворити приклади.
    """)


@app.cell
def _():
    example_generator = random.Random(4)
    example_generator.choice([1, 2, 3])


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Щоб вибрати ключ словника, спершу перетворімо його ключі на список. `choices` дає змогу задавати ваги пропорційно до частот.
    """)


@app.cell
def _(word_counter):
    weighted_generator = random.Random(4)
    random_words = list(word_counter)
    random_sample = weighted_generator.choices(random_words, weights=list(word_counter.values()), k=8)
    " ".join(random_sample)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Окремі випадкові слова добре показують словниковий склад, але між сусідніми словами немає зв'язку.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Біграми

    **Біграма** — це пара послідовних слів; три послідовні слова утворюють **триграму**.
    Словник частот біграм використовує кортежі слів як ключі.
    Рухоме вікно пам'ятає останні слова, потрібні для наступної пари.
    """)


@app.function
def count_bigram(window: list[str], counts: dict[tuple[str, str], int]) -> None:  # noqa: D103
    bigram = (window[0], window[1])
    counts[bigram] = counts.get(bigram, 0) + 1


@app.function
def count_bigrams(words: list[str]) -> dict[tuple[str, str], int]:  # noqa: D103
    counts: dict[tuple[str, str], int] = {}
    window: list[str] = []
    for word in words:
        window.append(word)
        if len(window) == 2:
            count_bigram(window, counts)
            window.pop(0)
    return counts


@app.cell
def _(cleaned_words):
    bigram_counter = count_bigrams(cleaned_words)
    common_bigrams = sorted(bigram_counter.items(), key=second_element, reverse=True)[:5]
    common_bigrams
    return (bigram_counter,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Частотні біграми показують, які пари слів часто з'являються поруч. Вибір біграм із вагами частот створює випадкову, але текстоподібну послідовність.
    """)


@app.cell
def _(bigram_counter):
    bigram_generator = random.Random(0)
    available_bigrams = list(bigram_counter)
    bigram_weights = list(bigram_counter.values())
    sampled_bigrams = bigram_generator.choices(available_bigrams, weights=bigram_weights, k=6)
    " ".join(" ".join(pair) for pair in sampled_bigrams)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Аналіз Маркова

    Модель Маркова зберігає для кожного слова список слів, які йдуть за ним.
    Повторення наступного слова у списку зберігає його частоту, тож випадковий вибір природно надає йому більшу ймовірність.
    """)


@app.cell
def _():
    sample_transition_text = """Moon follows river, river follows stone.
    River meets water, and water follows moon.
    Moon watches river while river follows water."""
    transition_words = [clean_word(word) for line in sample_transition_text.splitlines() for word in split_line(line)]
    transition_words
    return (transition_words,)


@app.function
def add_bigram(bigram: tuple[str, str], successors: dict[str, list[str]]) -> None:  # noqa: D103
    first_word, second_word = bigram
    successors.setdefault(first_word, []).append(second_word)


@app.function
def build_successor_map(words: list[str]) -> dict[str, list[str]]:  # noqa: D103
    successors: dict[str, list[str]] = {}
    window: list[str] = []
    for word in words:
        window.append(word)
        if len(window) == 2:
            add_bigram((window[0], window[1]), successors)
            window.pop(0)
    return successors


@app.cell
def _(transition_words):
    successor_map = build_successor_map(transition_words)
    successor_map
    return (successor_map,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Список наступників дає змогу згенерувати текст: щоразу вибираємо одного з можливих наступників поточного слова.
    """)


@app.function
def generate_text(successors: dict[str, list[str]], start_word: str, length: int) -> list[str]:  # noqa: D103
    generator = random.Random(2)
    generated_words = [start_word]
    for _ in range(length):
        options = successors.get(generated_words[-1])
        if not options:
            break
        generated_words.append(generator.choice(options))
    return generated_words


@app.cell
def _(successor_map):
    generated_text = generate_text(successor_map, "moon", 12)
    " ".join(generated_text)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Якщо програма поводиться неочікувано, перевіряйте код і дані, запускайте малі експерименти та формулюйте гіпотези про причину.
    Коли помилка ховається у складній програмі, спростіть приклад до найменшої версії, яка її відтворює.
    Після перерви іноді легше побачити те, що раніше вислизало.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **типове значення:** аргумент, який використовується, якщо значення не вказане;

    **псевдовипадкове число:** число з детермінованої послідовності, яка виглядає випадковою;

    **біграма:** послідовність із двох елементів;

    **триграма:** послідовність із трьох елементів;

    **n-грама:** послідовність із довільної кількості елементів.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    Метод словника `setdefault` може створити початковий список або повернути вже наявний.
    Попросіть помічника переписати операцію додавання наступного слова за допомогою цього методу, а потім порівняйте результати.
    Також обговоріть відмінності між генерацією тексту ланцюгами Маркова та великими мовними моделями.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: частоти триграм

    Напишіть `count_trigrams` і рухоме вікно, яке рахує кількість появ кожної послідовності з трьох слів.
    Перевірте результат на тексті книжки та виведіть найчастотніші триграми.
    """)


@app.function
def count_trigrams(words: list[str]) -> dict[tuple[str, str, str], int] | None:
    """Порахуйте триграми в послідовності слів."""
    pass


@app.cell
def _(cleaned_words):
    trigram_counts = count_trigrams(cleaned_words)
    trigram_counts


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: біграми як ключі

    Змініть карту наступників так, щоб ключем була біграма, а значенням — список можливих наступних слів.
    Реалізуйте `add_trigram`, перевірте її на короткому тексті та потім побудуйте карту для книжки.
    """)


@app.function
def add_trigram(trigram: tuple[str, str, str], successors: dict[tuple[str, str], list[str]]) -> None:
    """Додайте наступне слово до списку наступників біграми."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: генерування з біграм

    Використовуючи карту, де ключ — біграма, згенеруйте ще 50 слів.
    Після кожного кроку зсуньте біграму на одне слово й додайте вибраного наступника.
    Як бонус, повторіть дослід із триграмами й порівняйте отриманий текст.
    """)


@app.function
def generate_from_bigram_map(
    successor_map: dict[tuple[str, str], list[str]], start: tuple[str, str], length: int
) -> list[str] | None:
    """Генеруйте текст, використовуючи біграми як контекст."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap12.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_11.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_13.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
