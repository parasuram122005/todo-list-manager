
import json
import os
from datetime import datetime

FILENAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(tasks):
    title = input("Task title: ")
    priority = input("Priority (High/Medium/Low): ").capitalize() or "Medium"
    deadline = input("Deadline (YYYY-MM-DD or skip): ")
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "deadline": deadline,
        "status": "Pending",
        "created": datetime.now().strftime("%Y-%m-%d")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{title}' added!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    print(f"\n{'ID':<4} {'Title':<30} {'Priority':<10} {'Status':<12} {'Deadline'}")
    print("-" * 70)
    for t in tasks:
        print(f"{t['id']:<4} {t['title']:<30} {t['priority']:<10} {t['status']:<12} {t['deadline']}")

def complete_task(tasks):
    view_tasks(tasks)
    try:
        tid = int(input("Enter task ID to mark complete: "))
        for t in tasks:
            if t["id"] == tid:
                t["status"] = "Done"
                save_tasks(tasks)
                print("Task marked as complete!")
                return
        print("Task not found.")
    except ValueError:
        print("Invalid ID.")

def delete_task(tasks):
    view_tasks(tasks)
    try:
        tid = int(input("Enter task ID to delete: "))
        tasks[:] = [t for t in tasks if t["id"] != tid]
        save_tasks(tasks)
        print("Task deleted.")
    except ValueError:
        print("Invalid ID.")

def main():
    tasks = load_tasks()
    while True:
        print("\n=== To-Do Manager ===")
        print("1. Add task\n2. View tasks\n3. Complete task\n4. Delete task\n5. Exit")
        choice = input("Choose: ")
        if choice == "1": add_task(tasks)
        elif choice == "2": view_tasks(tasks)
        elif choice == "3": complete_task(tasks)
        elif choice == "4": delete_task(tasks)
        elif choice == "5": break
        else: print("Invalid choice.")

if __name__ == "__main__":
    main()
