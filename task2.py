"""Поиск шрифтов по .html файлу.

Ищет все шрифты, упомянутые в файле и выводит без повторений.
"""

import re


def get_font_names(text):
    return sorted(set(re.findall(r"font-family: '(.+?)'", text)))


def main():
    with open("task2.html", encoding="utf-8") as f:
        text = f.read()
    print("Имена всех шрифтов из файла:", ", ".join(get_font_names(text)))


if __name__ == "__main__":
    main()
