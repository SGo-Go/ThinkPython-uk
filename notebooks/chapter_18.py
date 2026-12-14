# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
"""Ukrainian translation of Think Python, Chapter 18, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import doctest
    import math
    import unittest
    from collections import Counter, defaultdict, namedtuple

    import marimo as mo
    Point = namedtuple("Point", ["x", "y"])


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_17.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Додаткові можливості Python

    Python має інструменти, які не обов'язкові для розв'язання задач, але можуть зробити код коротшим, зрозумілішим або ефективнішим.
    У цьому розділі розглянемо набори, лічильники, вирази та кілька компактних типів і засобів тестування.
    """)


@app.class_definition
class PokerHand:
    """Minimal hand type for collection and partition examples."""

    def __init__(self, label: str = "") -> None:
        """Initialize an empty hand."""
        self.label = label
        self.cards: list[tuple[int, int]] = []

    def add_card(self, card: tuple[int, int]) -> None:
        """Add a card represented by suit and rank."""
        self.cards.append(card)

    def partition(self) -> dict[int, PokerHand] | None:
        """Group the hand into one hand per suit."""
        return None


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Множини

    Множина зберігає унікальні елементи без фіксованого порядку.
    Додайте елемент методом `add`; повторне додавання не створює копії.
    """)


@app.cell
def _():
    letters = set()
    letters.add("a")
    letters.add("b")
    letters.add("a")
    letters, set("banana")
    return (letters,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Операції об'єднання й різниці працюють як відповідні операції над множинами:
    """)


@app.cell
def _(letters):
    other_letters = set("acd")
    letters | other_letters, letters - other_letters


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Множина допомагає знаходити дублікати й перевіряти, чи використовує слово лише доступні літери.
    """)


@app.function
def has_duplicates(values: list[object] | str) -> bool:  # noqa: D103
    return len(set(values)) < len(values)


@app.function
def uses_only(word: str, available: str) -> bool:  # noqa: D103
    return set(word) <= set(available)


@app.cell
def _():
    has_duplicates("abba"), uses_only("hello", "helo"), uses_only("hello", "hel")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Множини також дають змогу відняти словники ключів без окремого циклу:
    """)


@app.cell
def _():
    word_counter = {"the": 12, "quiet": 3, "doctor": 2}
    valid_words = ["the", "doctor"]
    set(word_counter) - set(valid_words)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Оператор `<=` перевіряє, чи є одна множина підмножиною іншої.
    """)


@app.cell
def _():
    is_subset = set("ab") <= set("abc")
    is_subset


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Лічильники

    `Counter` схожий на множину, але зберігає кількість появ кожного елемента.
    Його зручно використовувати для підрахунку символів та перевірки анаграм.
    """)


@app.cell
def _():
    letter_counter = Counter("banana")
    letter_counter["d"], letter_counter.most_common()
    return (letter_counter,)


@app.function
def are_anagrams(first: str, second: str) -> bool:  # noqa: D103
    return Counter(first) == Counter(second)


@app.cell
def _(letter_counter):
    are_anagrams("listen", "silent"), letter_counter + Counter("bans")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## `defaultdict`

    `defaultdict` створює значення для нового ключа за допомогою фабричної функції.
    Наприклад, `list` створить порожній список, до якого можна одразу додати елемент.
    """)


@app.cell
def _():
    grouped_values: defaultdict[str, list[str]] = defaultdict(list)
    grouped_values["new key"].append("new value")
    grouped_values["new key"], grouped_values["missing key"]


@app.cell
def _():
    words = ["opts", "post", "pots", "spot", "stop", "tops", "tea"]
    anagrams_by_signature: defaultdict[str, list[str]] = defaultdict(list)
    for word in words:
        anagrams_by_signature["".join(sorted(word))].append(word)
    dict(anagrams_by_signature)
    return (words,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Умовні вирази

    Умовний вираз вибирає одне з двох значень і записується всередині самого виразу.
    Він корисний для коротких розгалужень, але звичайний `if` краще читається для складної логіки.
    """)


@app.cell
def _():
    logarithm_input = 5
    logarithm_result = math.log(logarithm_input) if logarithm_input > 0 else float("nan")
    logarithm_result


@app.function
def factorial(number: int) -> int:  # noqa: D103
    return 1 if number == 0 else number * factorial(number - 1)


@app.cell
def _():
    factorial(6)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Типовий змінний аргумент слід задавати як `None`, а новий список створювати всередині функції.
    """)


@app.cell
def _():
    first_pouch = []
    second_pouch = []
    first_pouch.append("ключі")
    first_pouch, second_pouch


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Спискові включення

    Спискове включення будує новий список за коротким шаблоном.
    Воно відповідає циклу, який додає обчислене значення для кожного елемента.
    """)


@app.cell
def _():
    movie_title = "monty python and the holy grail"
    capitalized_title = " ".join(word.capitalize() for word in movie_title.split())
    capitalized_title


@app.cell
def _(words):
    palindromes = [word for word in words if word == word[::-1]]
    palindromes


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Генераторний вираз схожий на спискове включення, але не створює весь список наперед.
    """)


@app.cell
def _():
    sum(1 / 2**number for number in range(10))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## `any` та `all`

    `any` повертає `True`, якщо істинний хоча б один елемент.
    `all` повертає `True`, якщо істинні всі елементи.
    Генераторні вирази передають їм умову для послідовності.
    """)


@app.cell
def _():
    any(letter == "t" for letter in "monty"), all(letter in "banana" for letter in "ban")


@app.function
def uses_none(word: str, forbidden: str) -> bool | None:
    """Return whether the word avoids all forbidden letters."""
    return None


@app.function
def uses_all(word: str, required: str) -> bool:  # noqa: D103
    return all(letter in word for letter in required)


@app.cell
def _():
    uses_none("banana", "xyz"), uses_none("apple", "efg"), uses_all("banana", "ban")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Іменовані кортежі

    `namedtuple` створює легкий клас із фіксованими полями.
    Іменовані кортежі доступні за атрибутами та індексами, але залишаються незмінними.
    """)


@app.cell
def _():
    point = Point(1, 2)
    point, point.x, point[0], tuple(point)
    return (point,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Як і звичайний кортеж, іменований кортеж можна розпакувати:
    """)


@app.cell
def _(point):
    coordinate_x, coordinate_y = point
    coordinate_x, coordinate_y


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Пакування іменованих аргументів

    Параметр `**kwargs` збирає іменовані аргументи у словник.
    Оператор `**` виконує зворотну дію й передає пари словника як аргументи.
    """)


@app.function
def describe_arguments(**kwargs: object) -> dict[str, object]:  # noqa: D103
    return kwargs


@app.cell
def _():
    point_arguments = {"x": 1, "y": 2}
    Point(**point_arguments), describe_arguments(color="green", visible=True)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження й тести

    Doctest перевіряє приклади, записані в документації функції.
    `unittest` збирає перевірки в окремі методи тестового класу.
    """)


@app.class_definition
class TestAddition(unittest.TestCase):
    """Example test case for unittest."""

    def test_add(self) -> None:
        """Check a basic addition result."""
        self.assertEqual(2 + 2, 4)


@app.function
def add(first: int, second: int) -> int:
    """Add two integers.

    >>> add(2, 2)
    4
    """
    return first + second


@app.cell
def _():
    doctest_case = doctest.DocTestParser().get_doctest(add.__doc__ or "", {"add": add}, "add", "<string>", 0)
    doctest_result = doctest.DocTestRunner().run(doctest_case)
    unittest_suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestAddition)
    unittest_result = unittest.TextTestRunner(stream=None, verbosity=0).run(unittest_suite)
    doctest_result, unittest_result.wasSuccessful(), unittest_result.testsRun


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Поганий тест корисний для демонстрації діагностики, але його не запускаємо разом з успішним прикладом, щоб перевірки ноутбука залишалися зеленими.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    Запитайте про оператори множин і `Counter`, різницю між списковими та генераторними виразами, застосування іменованих кортежів і тестове виявлення `unittest`.
    Перевіряйте запропонований код на невеликих прикладах.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: заборонені літери

    Реалізуйте `uses_none`, яка повертає `True`, якщо слово не містить жодної забороненої літери.
    Перевірте великі й малі літери та порожній рядок.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: літери для слова

    Реалізуйте `can_spell(letters, word)`, яка перевіряє, чи можна скласти слово з наданих літер.
    Кожну літеру можна використати не більше разу, ніж вона трапляється у наборі.
    """)


@app.function
def can_spell(letters: str, word: str) -> bool | None:
    """Check whether a tile multiset can spell a word."""
    return None


@app.cell
def _():
    [can_spell("table", word) for word in ["belt", "late", "beet"]]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: розділення покерної руки за мастю

    Реалізуйте `PokerHand.partition`, яка повертає руку для кожної масті.
    Це допоможе перевірити флеші та стріт-флеші.
    """)


@app.cell
def _():
    sample_poker_hand = PokerHand("приклад")
    for _card in [(0, 3), (0, 10), (1, 12), (2, 13)]:
        sample_poker_hand.add_card(_card)
    sample_poker_hand.partition()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправи: рекурсія

    Реалізуйте рекурсивну функцію `fibonacci`, яка повертає число Фібоначчі з заданим індексом.
    Також реалізуйте `binomial_coeff(n, k)` для біноміального коефіцієнта.
    Перевірте результати для невеликих аргументів.
    """)


@app.function
def fibonacci(number: int) -> int | None:
    """Return a Fibonacci number by its index."""
    return None


@app.function
def binomial_coeff(number: int, successes: int) -> int | None:
    """Return a binomial coefficient."""
    return None


@app.cell
def _():
    fibonacci(10), binomial_coeff(10, 4)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: рядкове представлення колоди

    Реалізуйте `__str__` у класі колоди так, щоб кожна карта з'являлася на окремому рядку.
    """)


@app.cell
def _():
    class Deck:
        """A minimal deck for the string-formatting exercise."""

        def __str__(self) -> str:
            """Return one card per line."""
            pass

    deck_exercise_stub = Deck
    deck_exercise_stub


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap18.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_17.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
