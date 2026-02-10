tasks = []

def show_tasks():
    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "Done" if task["completed"] else "Pending"
            print(f"{i}. {task['title']} - {status}")

def add_task():
    title = input("\nEnter task title: ")
    tasks.append({"title": title, "completed": False})
    print("Task added successfully!")

def update_task():
    show_tasks()
    index = int(input("\nEnter task number to update: ")) - 1
    if 0 <= index < len(tasks):
        new_title = input("Enter new task title: ")
        tasks[index]["title"] = new_title
        print("Task updated successfully!")
    else:
        print("Invalid task number.")

def complete_task():
    show_tasks()
    index = int(input("\nEnter task number to mark as completed: ")) - 1
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as completed!")
    else:
        print("Invalid task number.")

def delete_task():
    show_tasks()
    index = int(input("\nEnter task number to delete: ")) - 1
    if 0 <= index < len(tasks):
        tasks.pop(index)
        print("Task deleted successfully!")
    else:
        print("Invalid task number.")

while True:
    print("\n1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Mark Task as Completed")
    print("5. Delete Task")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        update_task()
    elif choice == "4":
        complete_task()
    elif choice == "5":
        delete_task()
    elif choice == "6":
        break
    else:
        print("Invalid choice.")
