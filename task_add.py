"""Поиск по мусорному файлу.

Ищет в файле, полном мусора, даты, номера телефона и имена файлов
разного формата записи.
"""

import re

DATE_PATTERN = (r"(?<![A-Za-z0-9])(?:\d{4}[-/.]\d{2}[-/.]\d{2}|"
               r"\d{2}[-/.]\d{2}[-/.]\d{4})(?![A-Za-z0-9])")
NUMBER_PATTERN = r"(?<![A-Za-z0-9])\+?(?:[()-]?\d){10,}(?![A-Za-z0-9])"
FILE_PATTERN = r"(?<![A-Za-z0-9])[\w#()-]+\.[0-9]*[a-z]+[0-9]*(?![A-Za-z0-9])"


def main():
    with open("task_add.txt", encoding="utf-8") as f:
        text = f.read()

    dates = re.findall(DATE_PATTERN, text)
    print("Количество дат в файле:", len(dates))
    print("Даты из файла:", ", ".join(dates))

    numbers = re.findall(NUMBER_PATTERN, text)
    print("Количество номеров телефона в файле:", len(numbers))
    print("Номера телефона из файла:", ", ".join(numbers))

    files = re.findall(FILE_PATTERN, text)
    print("Количество имен файлов в файле:", len(files))
    print("Имена файлов из файла:", ", ".join(files))


if __name__ == "__main__":
    main()
