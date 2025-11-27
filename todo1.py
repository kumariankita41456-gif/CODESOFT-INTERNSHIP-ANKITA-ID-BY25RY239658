
todo_list = []

def show_menu():
    print("\n----- TO-DO LIST MENU -----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter new task: ")
        todo_list.append(task)
        print("Task added!")

    elif choice == '2':
        if not todo_list:
            print("No tasks found!")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(todo_list, 1):
                print(f"{i}. {task}")

    elif choice == '3':
        if not todo_list:
            print("No tasks to update!")
        else:
            task_num = int(input("Enter task number to update: "))
            if 1 <= task_num <= len(todo_list):
                new_task = input("Enter new task description: ")
                todo_list[task_num - 1] = new_task
                print("Task updated!")
            else:
                print("Invalid task number!")

    elif choice == '4':
        if not todo_list:
            print("No tasks to delete!")
        else:
            task_num = int(input("Enter task number to delete: "))
            if 1 <= task_num <= len(todo_list):
                removed = todo_list.pop(task_num - 1)
                print(f"Task '{removed}' deleted!")
            else:
                print("Invalid task number!")

    elif choice == '5':
        print("Exiting the To-Do List Application. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
