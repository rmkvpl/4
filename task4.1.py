# TODO решите задачу
import json
def task() -> float:
    with open('input.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    total = 0.0
    for course in data:
        total += course["score"] * course["weight"]

    return round(total, 3)
    ...


print(task())
