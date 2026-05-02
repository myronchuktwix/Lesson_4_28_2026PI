import json
from task import Task

FILE_NAME = "tasks.json"

def load_tasks():
    tasks = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            for item in data:
                task = Task.from_dict(item)
                tasks.append(task)
    except:
        print("Файл не знайдено, створюємо новий")
    return tasks

def save_tasks(tasks):
    data = []
    for task in tasks:
        data.append(task.to_dict())

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file)