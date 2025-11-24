tasks = []
def add_task():
    """Add a new task"""
    task_name = input("Enter the task you want to add: ")
    tasks.append({"task": task_name, "completed": False})
    print("✔ Task added successfully!\n")
def view_tasks():
    """Display all tasks"""
    if not tasks:
        print("No tasks available.\n")
        return

    print("\nYour Tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "✔ Done" if task["completed"] else "✘ Not Done"
        print(f"{index}. {task['task']}  --> {status}")
    print()
def update_task():
    """Edit an existing task"""
    view_tasks()
    if not tasks:
        return

    try:
        task_no = int(input("Enter the task number you want to update: "))
        new_name = input("Enter the new task name: ")
        tasks[task_no - 1]["task"] = new_name
        print("✔ Task updated successfully!\n")
    except:
        print("⚠ Invalid input. Please try again.\n")


def delete_task():
    """Remove a task"""
    view_tasks()
    if not tasks:
        return

    try:
        task_no = int(input("Enter the task number you want to delete: "))
        removed = tasks.pop(task_no - 1)
        print(f"✔ Deleted: {removed['task']}\n")
    except:
        print("⚠ Invalid input. Please try again.\n")


def mark_complete():
    """Mark a task as completed"""
    view_tasks()
    if not tasks:
        return

    try:
        task_no = int(input("Enter the task number to mark as complete: "))
        tasks[task_no - 1]["completed"] = True
        print("✔ Task marked as complete!\n")
    except:
        print("⚠ Invalid input. Please try again.\n")


# Main program loop
while True:
    print("========== TO-DO LIST MENU ==========")
    print("1. Add a Task")
    print("2. View All Tasks")
    print("3. Update a Task")
    print("4. Delete a Task")
    print("5. Mark Task as Complete")
    print("6. Exit")
    print("=====================================")

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        mark_complete()
    elif choice == "6":
        print("Thank you for using the To-Do List App. Goodbye!")
        break
    else:
        print("⚠ Invalid choice. Please enter a number between 1 and 6.\n")
