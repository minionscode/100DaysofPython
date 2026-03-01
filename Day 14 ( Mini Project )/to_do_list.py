# to do list mini project
name = input("Enter your name: ")
tasks = []
print("Welcome", name)
while True:
    choice = int(input("Enter 1 to add task, 2 to view tasks, 3 to delete task and 4 to exit: "))
    if choice == 1:
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added successfully")
    elif choice == 2:
        if len(tasks) == 0:
            print("No tasks available")
        else:
            print("Your tasks are: ")
            i = 1
            for task in tasks:
                print(i, task)
                i += 1
    elif choice == 3:
        if len(tasks) == 0:
            print("No task to delete")
        else:
            task_to_remove = int(input("Enter task number to delete: "))
            if task_to_remove >= 1 and task_to_remove <= len(tasks):
                tasks.pop(task_to_remove - 1)
                print("Task deleted successfully")
            else:
                print("Invalid task number")
    elif choice == 4:
        print("Goodbye", name)
        break
    else:
        print("Invalid choice")