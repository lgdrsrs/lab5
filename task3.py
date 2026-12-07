"""Упорядочивание таблицы.

Упорядочивает ячейки, идущие друг за другом, внутри которых
данные записаны в различном порядке.
Записывает результат в новый файл формата csv.
"""

import csv
import re


def main():
    with open("task3.txt", encoding="utf-8") as f:
        text = f.read()

    dates = re.findall(r"\d{4}-\d{2}-\d{2}", text)
    emails = re.findall(r"\S+@\S+", text)
    websites = re.findall(r"https?://\S+", text)
    surnames = re.findall(r"\b[A-Z][a-z]+", text)
    identification_numbers = re.findall(r"(?<=\s)\d+(?=\s)", text)

    rows = list(zip(identification_numbers, surnames, emails, dates, websites))

    with open("task3.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Surname", "Email", "Date", "Website"])
        writer.writerows(rows)
    print("Таблица успешно упорядочена и записана в task3.csv")


if __name__ == "__main__":
    main()
