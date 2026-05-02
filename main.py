from storage import load_tasks, save_tasks
from task import Task


def print_tasks(tasks):
    if not tasks:
        print("Немає задач")
        return
    for task in tasks:
        print(f"[{task.id}] {task.title} - {task.status}")


def get_next_id(tasks):
    max_id = 0

    for task in tasks:
        if task.id > max_id:
            max_id = task.id

    return max_id + 1


tasks = load_tasks()

while True:
    print("Головне меню")
    print("1.Показати всі задачі")
    print("2.Додати задачу")
    print("3.Видалити задачу")
    print("4.Позначити як виконану")
    print("5.Редагувати задачу")
    print("6.Пошук")
    print("7.Сортування задач")
    print("0.Вихід")
    choice = input("Вибери цифру: ")

    if choice == "1":
        print_tasks(tasks)

    elif choice == "2":
        title = input("Назва задачі: ")
        description = input("Опиши її: ")
        priority = input("Пріоритет задачі (low/medium/high): ")
        print("Задача збережена ")
        new_task = Task(get_next_id(tasks), title, description, priority)
        tasks.append(new_task)
        save_tasks(tasks)

    elif choice == "3":
        try:
            task_id = int(input("Введи ID: "))
            for task in tasks:
                if task.id == task_id:
                    tasks.remove(task)
                    save_tasks(tasks)
                    break
            else:
                print("Невірний ID")
        except ValueError:
            print("Потрібно вводити число")

    elif choice == "4":
        try:
            task_id = int(input("Введи ID задачі: "))
            for task in tasks:
                if task.id == task_id:
                    task.status = "done"
                    save_tasks(tasks)
                    break
            else:
                print("Задачу не знайдено, можливо невірний ID")
        except ValueError:
            print("Введи число")

    elif choice == "5":
        task_id = int(input("Введи ID: "))

        for task in tasks:
            if task.id == task_id:
                task.title = input("Нова назва: ")
                task.description = input("Новий опис: ")
                task.priority = input("Новий пріоритет: ")
                save_tasks(tasks)
                break
        else:
            print("Не знайдено")
        
    elif choice == "6":
        word = input("Введи слово: ")
        for task in tasks:
            if word.lower() in task.title.lower():
                print(task.id, task.title, task.priority)
    
    elif choice == "7":
        print("Високий пріоритет: ")
        for task in tasks:
            if task.priority == "high":
                print(task.id, task.title, task.status)

        print("Середній пріоритет: ")
        for task in tasks:
            if task.priority == "medium":
                print(task.id, task.title, task.status)

        print("Низький пріоритет: ")
        for task in tasks:
            if task.priority == "low":
                print(task.id, task.title, task.status)

    elif choice == "0":
        print("Вихід ")
        break

    else:
        print("Невірний вибір")