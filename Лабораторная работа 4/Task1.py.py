import json

# Загружаем данные из файла
with open('input.json', 'r', encoding='utf-8') as f:
    json_data = json.load(f)


def task() -> float:
    total = 0.0

    # Проходим по каждому словарю в списке
    for item in json_data:
        score = item["score"]
        weight = item["weight"]
        total += score * weight  # умножаем и добавляем к сумме

    # Округляем до 3 знаков после запятой
    result = round(total, 3)
    return result


# Вызываем функцию и печатаем результат
print(task())
