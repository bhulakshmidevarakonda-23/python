
class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})
        print("Task added successfully")

    def remove_tasks(self, task):
        for t in self.tasks:
            if t["task"] == task:
                self.tasks.remove(t)
                print("Task removed successfully")
                return
        print("Task not found")

    def mark_completed(self, task):
        for t in self.tasks:
            if t["task"] == task:
                t["completed"] = True
                print("Task marked as completed")
                return
        print("Task not found")

    def display_tasks(self):
        if not self.tasks:
            print("No tasks found")
            return

        for t in self.tasks:
            status = "Completed" if t["completed"] else "Not completed"
            print(f"Task: {t['task']}, Status: {status}")

    def clear_tasks(self):
        self.tasks.clear()
        print("All tasks cleared successfully")


# Creating an object
todo = TodoList()

# Menu-driven program
while True:
    print("\n----- TODO LIST MENU -----")
    print("1. Add task")
    print("2. Remove task")
    print("3. Mark task as completed")
    print("4. Display tasks")
    print("5. Clear all tasks")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter the task: ")
        todo.add_task(task)

    elif choice == "2":
        task = input("Enter the task to remove: ")
        todo.remove_tasks(task)

    elif choice == "3":
        task = input("Enter the task to mark as completed: ")
        todo.mark_completed(task)

    elif choice == "4":
        todo.display_tasks()

    elif choice == "5":
        todo.clear_tasks()

    elif choice == "6":
        print("Exiting Todo List. Goodbye!")
        break

    else:
        print("Invalid choice")
