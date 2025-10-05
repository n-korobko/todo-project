import json
import os

FILENAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file)

def add_task(task, tasks):
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task: {task}")

def list_tasks(tasks):
    if not tasks:
        print("No tasks yet!")
    else:
        print("\n Your tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def remove_task(index, tasks):
    try:
        removed = tasks.pop(index - 1)
        save_tasks(tasks)
        print(f"Removed task: {removed}")
    except IndexError:
        print("Invalid task number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add task")
        print("2. Show tasks")
        print("3. Remove task")
        print("4. Exit")

        choice = input("Choose an option: ")
        
        if choice == "1":
            task = input("Enter your task:")
            add_task(task, tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            list_tasks(tasks)
            num = int(input("Enter the number of the task to remove: "))
            remove_task(num, tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
if __name__ == "__main__":
    main()
    
  