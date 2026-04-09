import csv
import json
from io import StringIO

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    # читаем файл
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as f:
        csv_content = f.read()

    csv_file_izn = StringIO(csv_content)
    csv_reader = csv.DictReader(csv_file_izn)
    data = list(csv_reader)

    # Записываем в JSON файл
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4, ensure_ascii=False)

    # Выводим на экран
    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")


if __name__ == '__main__':
    task()





