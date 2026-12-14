# /// script
# dependencies = [
#     "marimo>=0.26.1",
#     "pyyaml==6.0.4",
# ]
# ///
# Original work: Think Python, 3rd edition by Allen B. Downey; Ukrainian translation and Marimo adaptation by SGo-Go.
# Book text and translation: CC BY-NC-SA 4.0 (see LICENSE); Python code: MIT where applicable (see LICENSE-CODE).
# ruff: noqa: RUF002
"""Ukrainian translation of Think Python, Chapter 13, adapted for Marimo."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import hashlib
    import shelve
    from pathlib import Path
    from tempfile import TemporaryDirectory

    import marimo as mo
    import yaml

    temporary_directory = TemporaryDirectory(prefix="think-python-chapter-13-")
    work_root = Path(temporary_directory.name)
    photos_directory = work_root / "photos"
    january_directory = photos_directory / "jan-2023"
    february_directory = photos_directory / "feb-2023"
    data_directory = work_root / "photo-info"
    january_directory.mkdir(parents=True)
    february_directory.mkdir()
    data_directory.mkdir()
    (photos_directory / "notes.txt").write_text("photos are stored by month\n", encoding="utf-8")
    (january_directory / "photo1.jpg").write_bytes(b"sample image data")
    (january_directory / "photo2.jpg").write_bytes(b"sample image data")
    (february_directory / "photo3.jpg").write_bytes(b"another image")
    (february_directory / "readme.txt").write_text("not an image\n", encoding="utf-8")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_12.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_14.py/wasm)
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Файли й бази даних

    Короткочасна програма втрачає дані після завершення, тоді як постійна програма зберігає їх між запусками.
    Для збереження даних можна читати й записувати текстові файли або використовувати базу даних.
    Усі файлові приклади цього ноутбука працюють у тимчасовому каталозі, який автоматично прибирається.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Імена файлів і шляхи

    Файли розміщуються в каталогах, а шлях указує, де саме знайти файл.
    Відносний шлях залежить від поточного каталогу, абсолютний — ні.
    Для роботи зі шляхами зручно використовувати `pathlib.Path`.
    """)
    return


@app.cell
def _():
    current_directory = Path.cwd()
    absolute_notes_path = (photos_directory / "notes.txt").resolve()
    current_directory, absolute_notes_path
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Перевірмо вміст тимчасового каталогу й окремої папки з фотографіями:
    """)
    return


@app.cell
def _():
    sorted(path.name for path in photos_directory.iterdir()), sorted(path.name for path in january_directory.iterdir())
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Методи `exists`, `is_dir` та `is_file` перевіряють, чи існує шлях і на який тип об'єкта він указує.
    """)
    return


@app.cell
def _():
    (photos_directory.exists(), photos_directory.is_dir(), (january_directory / "photo1.jpg").is_file())
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Метод `joinpath` та оператор `/` безпечно поєднують частини шляху:
    """)
    return


@app.cell
def _():
    january_directory / "photo1.jpg"
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## f-рядки

    Текстовий файл можна використати як простий журнал спостережень.
    f-рядок підставляє значення виразів, розміщених у фігурних дужках.
    """)
    return


@app.cell
def _():
    observation_years = 1.5
    camels_spotted = 23
    observation_line = f"За {observation_years} року помічено {camels_spotted} верблюдів."
    observation_line
    return camels_spotted, observation_years


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Запишімо спостереження у файл, а потім прочитаймо збережений текст:
    """)
    return


@app.cell
def _(camels_spotted, observation_years):
    observation_path = work_root / "camel-spotting-book.txt"
    observation_path.write_text(
        f"Тривалість спостереження: {observation_years}\nКількість верблюдів: {camels_spotted}\n",
        encoding="utf-8",
    )
    observation_path.read_text(encoding="utf-8")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Усередині f-рядків можна форматувати вирази й вставляти списки та словники:
    """)
    return


@app.cell
def _():
    sample_list = [1, 2, 3]
    sample_dictionary = {"one": 1}
    f"Список: {sample_list}; словник: {sample_dictionary}"
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## YAML

    Конфігураційний файл зберігає параметри програми окремо від її коду.
    YAML — текстовий формат, який зручно читати й редагувати.
    Для незнайомих даних використовуйте `yaml.safe_load`, а не небезпечний універсальний завантажувач.
    """)
    return


@app.cell
def _():
    config = {
        "photo_dir": str(photos_directory),
        "data_dir": str(data_directory),
        "extensions": ["jpg", "jpeg"],
    }
    config
    return (config,)


@app.cell
def _(config):
    config_path = work_root / "config.yaml"
    config_path.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
    yaml_text = config_path.read_text(encoding="utf-8")
    yaml_text
    return (config_path,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Десеріалізація відновлює структуру даних зі збереженого тексту:
    """)
    return


@app.cell
def _(config_path):
    config_readback = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    config_readback
    return (config_readback,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Збереження й повторне читання створюють рівні за вмістом словники, але це різні об'єкти в пам'яті.
    """)
    return


@app.cell
def _(config, config_readback):
    config == config_readback, config is config_readback
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Shelf

    Модуль `shelve` створює сховище за принципом словника, вміст якого зберігається на диску.
    Ключі та значення shelf зазвичай є рядками, але можуть містити й серіалізовані структури даних.
    """)
    return


@app.cell
def _():
    captions_path = data_directory / "captions"
    with shelve.open(str(captions_path), flag="c") as captions_db:
        captions_db["jan-2023/photo1.jpg"] = "Крупний план зображення"
        captions_db["feb-2023/photo3.jpg"] = "Знімок іншого об'єкта"
        shelf_keys = sorted(captions_db.keys())
        shelf_values = [captions_db[key] for key in shelf_keys]
    shelf_keys, shelf_values
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Список, прочитаний зі shelf, можна змінювати, але вкладені змінені об'єкти потрібно записати назад.
    """)
    return


@app.cell
def _():
    anagram_shelf_path = data_directory / "anagrams"
    with shelve.open(str(anagram_shelf_path), flag="n") as anagram_db:
        anagram_db["opst"] = ["opts", "post"]
        words_for_key = anagram_db["opst"]
        words_for_key.append("spot")
        anagram_db["opst"] = words_for_key
        stored_anagrams = anagram_db["opst"]
    stored_anagrams
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Перевірка однакових файлів

    Для точного порівняння файли відкривають у двійковому режимі й порівнюють послідовності байтів.
    Хеш-дайджест дає коротке представлення вмісту, яке зручно використовувати для пошуку кандидатів на дублікати.
    Для прикладу застосуємо SHA-256.
    """)
    return


@app.cell
def _():
    first_image_path = january_directory / "photo1.jpg"
    second_image_path = january_directory / "photo2.jpg"
    third_image_path = february_directory / "photo3.jpg"
    first_image_bytes = first_image_path.read_bytes()
    second_image_bytes = second_image_path.read_bytes()
    first_image_bytes == second_image_bytes, type(first_image_bytes).__name__
    return first_image_path, second_image_path, third_image_path


@app.function
def file_digest(path: Path) -> str:  # noqa: D103
    return hashlib.sha256(path.read_bytes()).hexdigest()


@app.cell
def _(first_image_path, second_image_path, third_image_path):
    file_digest(first_image_path), file_digest(second_image_path), file_digest(third_image_path)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    Якщо два файли мають однаковий дайджест, їх можна порівняти безпосередньо, щоб підтвердити збіг.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Обхід каталогів

    Рекурсивний обхід починається з одного каталогу, додає знайдені файли й переходить у кожен підкаталог.
    """)
    return


@app.function
def walk_files(directory: Path) -> list[Path]:  # noqa: D103
    found_files: list[Path] = []
    for path in directory.iterdir():
        if path.is_file():
            found_files.append(path)
        elif path.is_dir():
            found_files.extend(walk_files(path))
    return found_files


@app.cell
def _():
    [str(path.relative_to(photos_directory)) for path in walk_files(photos_directory)]
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Налагодження

    Пробіли, табуляції та символи нового рядка складно помітити у звичайному виводі.
    Функція `repr` показує їхні escape-послідовності.
    """)
    return


@app.cell
def _():
    whitespace_sample = "1 2\t 3\n 4"
    print(whitespace_sample)
    repr(whitespace_sample)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Вправи

    ### Запитайте у віртуального помічника

    Обговоріть різницю між короткочасними й постійними програмами, відносними й абсолютними шляхами, текстовим і двійковим режимами.
    Також запитайте про YAML, shelf, байтові рядки та хеш-функції.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: заміна у файлі

    Напишіть `replace_all`, яка читає вихідний файл, замінює кожен збіг шаблону та записує результат у цільовий файл.
    Цільовий файл потрібно створити, якщо його ще немає.
    """)
    return


@app.function
def replace_all(pattern: str, replacement: str, source_path: Path, destination_path: Path) -> None:
    """Замініть входження шаблону у файлі та запишіть результат."""
    pass


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: словник анаграм у shelf

    Реалізуйте `add_word`, яка сортує літери слова й додає його до відповідного списку в shelf.
    Якщо ключа ще немає, створіть список із цим словом.
    """)
    return


@app.function
def sort_letters(word: str) -> str:  # noqa: D103
    return "".join(sorted(word))


@app.function
def add_word(word: str, shelf: shelve.Shelf[list[str]]) -> None:
    """Додайте слово до групи анаграм у shelf."""
    pass


@app.cell
def _():
    sort_letters("pots")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ### Вправа: дублікати зображень

    Знайдіть файли із заданими розширеннями в каталозі та всіх його підкаталогах.
    Обчисліть дайджест кожного файла й згрупуйте шляхи з однаковими дайджестами.
    Залиште в результаті лише групи, що містять більше одного шляху.
    """)
    return


@app.function
def find_duplicate_images(root: Path, extensions: set[str]) -> dict[str, list[Path]]:
    """Знайдіть зображення з однаковим вмістом."""
    pass


@app.cell
def _():
    duplicate_groups = None
    duplicate_groups
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    [*Think Python*, 3-тє видання](https://allendowney.github.io/ThinkPython/index.html)

    Copyright 2024 [Allen B. Downey](https://allendowney.com).

    Ліцензія на код: [MIT License](https://mit-license.org/).

    Ліцензія на текст і цей переклад: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

    Український переклад і адаптація для Marimo: SGo-Go.

    [![Оригінал](https://img.shields.io/badge/ThinkPython-original-1565C0?style=for-the-badge&logo=jupyter&logoColor=white)](https://colab.research.google.com/github/AllenDowney/ThinkPython/blob/v3/chapters/chap13.ipynb)

    [![Зміст книги "Думай на Python"](https://img.shields.io/badge/ThinkPython-Зміст-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://sgo-go.github.io/cs00/assets/downey-2024-think-python-uk/downey-2024-think-python-uk.html)

    [![Попередній розділ](https://img.shields.io/badge/ThinkPython-prev-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_12.py/wasm)
    [![Наступний розділ](https://img.shields.io/badge/ThinkPython-next-1565C0?style=for-the-badge&logo=python&logoColor=white)](https://molab.marimo.io/github/SGo-Go/ThinkPython-uk/blob/main/notebooks/chapter_14.py/wasm)
    """)
    return


if __name__ == "__main__":
    app.run()
