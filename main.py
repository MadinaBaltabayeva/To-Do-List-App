task_list = [ ]

def display_menu():
    """Display the main menu."""
    print("\nTo Do List Application")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

def view_tasks():
    """Display the list of tasks."""
    if not task_list:
        print("\nNo tasks available.")
    else:
        print("\nTasks:")
        for idx, task in enumerate(task_list, start=1):
            print(f"{idx}. {task}")
def add_task():
    """Add a new task to the list."""
    task = input("\nEnter the task: ")
    task_list.append(task)
    print(f'Task "{task}" added.')

def remove_task():
    """Remove a task from the list."""
    view_tasks()
    if task_list:
        try:
            task_num = int(input("\nEnter the task number to remove: "))
            if 1 <= task_num <= len(task_list):
                removed_task = task_list.pop(task_num - 1)
                print(f'Task "{removed_task}" removed.')
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    """Main function to run the To Do application."""
    while True:
        display_menu()
        choice = input("Choose an option (1-4): ")
        if choice == '1':
            view_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            remove_task()
        elif choice == '4':
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()