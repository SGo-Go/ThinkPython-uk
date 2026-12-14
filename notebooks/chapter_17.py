# /// script
# dependencies = [
#     "marimo>=0.26.1",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
"""Ukrainian translation of Think Python, Chapter 17, adapted for Marimo."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import random
    from typing import ClassVar

    import marimo as mo

    random_generator = random.Random(3)


    def find_defining_class(instance: object, method_name: str) -> type[object] | str:
        """Find the class in the method resolution order that defines a method."""
        for class_type in type(instance).__mro__:
            if method_name in vars(class_type):
                return class_type
        return f"Method {method_name} not found."


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_16.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_18.py/wasm)
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Наслідування

    Наслідування дає змогу створити клас як спеціалізацію вже наявного.
    Почнемо з карт, створимо колоду й руку гравця, а потім додамо підтип для підрахунку очок у бриджі.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Представлення карт

    У стандартній колоді є чотири масті та тринадцять рангів.
    Замість назв карт зберігатимемо числа, а списки класу `Card` відображатимуть числа на назви.
    Це кодування спрощує порівняння, але не є шифруванням.
    """)


@app.class_definition
class Card:
    """Represents one standard playing card."""

    suit_names: ClassVar[list[str]] = ["Трефи", "Бубни", "Чирви", "Піки"]
    rank_names: ClassVar[list[str | None]] = [
        None,
        "Туз",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "10",
        "Валет",
        "Дама",
        "Король",
        "Туз",
    ]

    def __init__(self, suit: int, rank: int) -> None:
        """Initialize an encoded suit and rank."""
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        """Return the card name."""
        return f"{self.rank_names[self.rank]} масті {self.suit_names[self.suit]}"

    def to_tuple(self) -> tuple[int, int]:
        """Return suit and rank for ordering."""
        return self.suit, self.rank

    def __eq__(self, other: object) -> bool:
        """Compare card suit and rank."""
        if not isinstance(other, Card):
            return False
        return self.to_tuple() == other.to_tuple()

    def __lt__(self, other: Card) -> bool:
        """Order cards by suit, then rank."""
        return self.to_tuple() < other.to_tuple()

    def __le__(self, other: Card) -> bool:
        """Compare cards using the total ordering."""
        return self.to_tuple() <= other.to_tuple()


@app.cell
def _():
    [Card.suit_names[index] for index in range(4)], Card.rank_names[12]


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Атрибути `suit` і `rank` описують окрему карту. Метод `__str__` перетворює їх на читабельну назву.
    """)


@app.cell
def _():
    queen_card = Card(1, 12)
    str(queen_card)
    return (queen_card,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Два об'єкти карти з однаковими кодами є рівними, навіть якщо це різні екземпляри.
    """)


@app.cell
def _(queen_card):
    duplicate_queen = Card(1, 12)
    lower_card = Card(1, 6)
    queen_card == duplicate_queen, queen_card is duplicate_queen, lower_card < queen_card
    return (lower_card,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Ранг і масть утворюють кортеж порядку. Лексикографічне порівняння дає повний порядок карт за мастю, а потім за рангом.
    """)


@app.cell
def _(lower_card, queen_card):
    lower_card.to_tuple(), queen_card.to_tuple(), lower_card <= queen_card


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Колоди

    Клас `Deck` містить список карт і надає операції для створення, перемішування, сортування та переміщення карт.
    """)


@app.class_definition
class Deck:
    """Represents a collection of playing cards."""

    def __init__(self, cards: list[Card]) -> None:
        """Initialize the card collection."""
        self.cards = cards

    @staticmethod
    def make_cards() -> list[Card]:
        """Create all 52 cards in a standard deck."""
        return [Card(suit, rank) for suit in range(4) for rank in range(2, 15)]

    def __str__(self) -> str:
        """Return one card per line."""
        return "\n".join(str(card) for card in self.cards)

    def take_card(self) -> Card:
        """Remove and return a card from the end of the deck."""
        return self.cards.pop()

    def put_card(self, card: Card) -> None:
        """Add a card to the deck."""
        self.cards.append(card)

    def shuffle(self) -> None:
        """Shuffle cards with a reproducible generator."""
        random_generator.shuffle(self.cards)

    def sort(self) -> None:
        """Sort cards by suit and rank."""
        self.cards.sort()

    def move_cards(self, other: Deck, number: int) -> None:
        """Move a number of cards to another collection."""
        for _ in range(number):
            other.put_card(self.take_card())


@app.cell
def _():
    full_deck = Deck(Deck.make_cards())
    len(full_deck.cards), str(Deck([Card(1, 12), Card(1, 6)]))
    return (full_deck,)


@app.cell
def _(full_deck):
    full_deck.shuffle()
    shuffled_top_cards = [str(card) for card in full_deck.cards[:4]]
    shuffled_top_cards


@app.cell
def _(full_deck):
    full_deck.sort()
    sorted_top_cards = [str(card) for card in full_deck.cards[:4]]
    sorted_top_cards


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `take_card` вилучає й повертає карту, `put_card` додає її, а `move_cards` делегує цим операціям передачу кількох карт.
    """)


@app.cell
def _(full_deck):
    dealt_card = full_deck.take_card()
    hand_example = Hand("Гравець 1")
    hand_example.put_card(dealt_card)
    len(full_deck.cards), str(hand_example)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Батьківські й дочірні класи

    Рука й колода зберігають карти та вміють додавати й вилучати їх.
    `Hand` успадковує ці можливості від `Deck`, але додає мітку гравця й починає з порожнього списку.
    """)


@app.class_definition
class Hand(Deck):
    """Represents cards held by one player."""

    def __init__(self, label: str = "") -> None:
        """Initialize an empty hand with a label."""
        self.label = label
        self.cards: list[Card] = []

    def __str__(self) -> str:
        """Return the hand label and cards."""
        cards = ", ".join(str(card) for card in self.cards)
        return f"{self.label}: {cards}"


@app.class_definition
class BridgeHand(Hand):
    """Represents a bridge hand with high-card scoring."""

    high_card_points: ClassVar[dict[str, int]] = {"Туз": 4, "Король": 3, "Дама": 2, "Валет": 1}

    def high_card_point_count(self) -> int:
        """Sum points from aces, kings, queens, and jacks."""
        return sum(self.high_card_points.get(card.rank_names[card.rank], 0) for card in self.cards)


@app.cell
def _(full_deck):
    bridge_hand = BridgeHand("Гравець 2")
    full_deck.shuffle()
    full_deck.move_cards(bridge_hand, 5)
    str(bridge_hand), bridge_hand.high_card_point_count()
    return (bridge_hand,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    `BridgeHand` спеціалізує руку: таблиця класу зіставляє старші карти з очками, а метод підсумовує їх для конкретного екземпляра.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження наслідування

    Пошук методу може проходити кількома класами в ланцюжку наслідування.
    Атрибут `__mro__` показує порядок, у якому Python шукає визначення.
    """)


@app.cell
def _(bridge_hand):
    (
        find_defining_class(bridge_hand, "shuffle").__name__,
        [class_type.__name__ for class_type in type(bridge_hand).__mro__],
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Словник

    **наслідування:** створення нового класу на основі наявного;

    **класова змінна:** значення, спільне для екземплярів класу;

    **батьківський клас:** клас, від якого успадковують;

    **дочірній клас:** клас, що успадковує інший клас;

    **делегування:** передавання роботи іншому методу;

    **спеціалізація:** розширення класу для окремого випадку.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    Обговоріть переваги й недоліки ООП, композицію замість наслідування та принцип підстановки Лісков.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: взятка у бриджі

    Створіть `Trick`, успадкований від `Deck`, і реалізуйте `find_winner`, яка визначає переможну карту з урахуванням масті та правил гри.
    """)


@app.class_definition
class Trick(Deck):
    """Represents one round of cards played in bridge."""

    def find_winner(self) -> Card | None:
        """Find the winning card in a trick."""
        return None


@app.cell
def _():
    trick_example = Trick([Card(1, 3), Card(1, 10), Card(1, 12), Card(2, 13)])
    trick_example.find_winner()


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправи: класифікація покерних рук

    Реалізуйте методи `has_flush`, `has_straight`, `has_straight_flush`, `has_pair` і `has_full_house`.
    Для стріта врахуйте, що туз може бути як перед двійкою, так і після короля, але послідовність не може переходити через межу колоди.
    """)


@app.class_definition
class PokerHand(Hand):
    """Represents a hand used for poker classification exercises."""

    def get_suit_counts(self) -> dict[int, int]:
        """Count cards in each suit."""
        counts: dict[int, int] = {}
        for card in self.cards:
            counts[card.suit] = counts.get(card.suit, 0) + 1
        return counts

    def get_rank_counts(self) -> dict[int, int]:
        """Count cards of each rank."""
        counts: dict[int, int] = {}
        for card in self.cards:
            counts[card.rank] = counts.get(card.rank, 0) + 1
        return counts

    def has_flush(self) -> bool | None:
        """Check whether at least five cards share a suit."""
        pass

    def has_straight(self, number: int = 5) -> bool | None:
        """Check whether the hand has consecutive ranks."""
        pass

    def has_straight_flush(self) -> bool | None:
        """Check whether the hand has a straight flush."""
        pass

    def has_pair(self) -> bool | None:
        """Check whether the hand contains a pair."""
        pass

    def has_full_house(self) -> bool | None:
        """Check whether the hand contains a full house."""
        pass


@app.cell
def _():
    example_poker_hand = PokerHand("Приклад")
    for _card in [Card(0, 10), Card(0, 11), Card(0, 12), Card(0, 13), Card(0, 14)]:
        example_poker_hand.put_card(_card)
    {
        "cards": str(example_poker_hand),
        "suit_counts": example_poker_hand.get_suit_counts(),
        "rank_counts": example_poker_hand.get_rank_counts(),
        "flush": example_poker_hand.has_flush(),
        "straight": example_poker_hand.has_straight(),
        "straight_flush": example_poker_hand.has_straight_flush(),
    }


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Перевірка змінюваних типових аргументів

    Змінний об'єкт як типове значення аргументу створюється один раз під час визначення функції й може ненавмисно розділятися між екземплярами.
    Конструктор `Kangaroo` створює новий список, якщо вміст не передано явно.
    """)


@app.class_definition
class Kangaroo:
    """Represents a kangaroo with a pouch."""

    def __init__(self, name: str, contents: list[object] | None = None) -> None:
        """Initialize a kangaroo with its own pouch list."""
        self.name = name
        self.contents = [] if contents is None else contents

    def __str__(self) -> str:
        """Describe the pouch contents."""
        contents = "\n".join(f"    {item}" for item in self.contents)
        return f"{self.name} has pouch contents:\n{contents}"

    def put_in_pouch(self, item: object) -> None:
        """Add an object to the pouch."""
        self.contents.append(item)


@app.cell
def _():
    first_kangaroo = Kangaroo("Канга")
    second_kangaroo = Kangaroo("Ру")
    first_kangaroo.put_in_pouch("ключі")
    str(first_kangaroo), str(second_kangaroo)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap17.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_16.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_18.py/wasm)
    """)


if __name__ == "__main__":
    app.run()
