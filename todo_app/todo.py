import json
import os

FILE_NAME = "tasks.json"


# -------------------------------
# Utility Functions
# -------------------------------

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)


# -------------------------------
# Core Features
# -------------------------------

def add_task(tasks):
    title = input("Enter task: ")
    task = {
        "title": title,
        "completed": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added!")


def list_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks):
        status = "✔" if task["completed"] else "✘"
        print(f"{i}. [{status}] {task['title']}")


def delete_task(tasks):
    list_tasks(tasks)
    try:
        index = int(input("Enter task index to delete: "))
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"🗑 Deleted: {removed['title']}")
    except (IndexError, ValueError):
        print("Invalid index.")


def mark_complete(tasks):
    list_tasks(tasks)
    try:
        index = int(input("Enter task index to mark complete: "))
        tasks[index]["completed"] = True
        save_tasks(tasks)
        print("🎉 Task marked as complete!")
    except (IndexError, ValueError):
        print("Invalid index.")


# -------------------------------
# CLI Menu
# -------------------------------

def main():
    tasks = load_tasks()

    while True:
        print("\n=== TO-DO LIST MENU ===")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task Complete")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            mark_complete(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()