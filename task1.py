"""Поиск слов по .txt файлу.

Ищет в файле и выводит слова, начинающиеся на букву 'с' и
слова после союза 'и' (без учета регистра).
"""

import re


def get_words_starting_with_s(text):
    words_starting_with_s = re.findall(r"\bс\w*", text, re.I)
    return sorted(set(words_starting_with_s))


def get_words_after_and(text):
    return re.findall(r"(?<=\b[иИ]\b )[а-яёА-ЯЁa-zA-Z]\w*\b(?!\.\w+)", text)


def main():
    with open("task1-ru.txt", encoding="utf-8") as f:
        text = f.read()
    words_starting_with_s = get_words_starting_with_s(text)
    words_after_and = get_words_after_and(text)

    print("Слова, начинающиеся с буквы 'с':")
    print(words_starting_with_s)
    print("Их количество:", len(words_starting_with_s))
    print()
    print("Слова, идущие после 'и':")
    print(words_after_and)
    print("Их количество:", len(words_after_and))


if __name__ == "__main__":
    main()
