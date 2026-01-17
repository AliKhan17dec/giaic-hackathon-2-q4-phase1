from app.service import TaskService
from storage.memory import MemoryStorage

def main():
    storage = MemoryStorage()
    service = TaskService(storage)

    while True:
        print("\n1. Add a new task")
        print("2. View all tasks")
        print("3. Update a task")
        print("4. Mark a task as complete")
        print("5. Delete a task")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter task title: ")
            try:
                service.add_task(title)
                print("Task added successfully.")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == "2":
            tasks = service.get_all_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for task in tasks:
                    status = "X" if task.completed else " "
                    print(f"{task.id}. [{status}] {task.title}")
        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to update: "))
                new_title = input("Enter new title: ")
                if service.update_task(task_id, new_title):
                    print("Task updated successfully.")
                else:
                    print("Invalid task ID.")
            except ValueError:
                print("Invalid input. Please enter a valid task ID.")
            except Exception as e:
                print(f"Error: {e}")
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to mark as complete: "))
                if service.mark_task_as_complete(task_id):
                    print("Task marked as complete.")
                else:
                    print("Invalid task ID.")
            except ValueError:
                print("Invalid input. Please enter a valid task ID.")
        elif choice == "5":
            try:
                task_id = int(input("Enter task ID to delete: "))
                if service.delete_task(task_id):
                    print("Task deleted successfully.")
                else:
                    print("Invalid task ID.")
            except ValueError:
                print("Invalid input. Please enter a valid task ID.")
        elif choice == "6":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
