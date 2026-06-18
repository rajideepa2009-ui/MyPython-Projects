task = []
while True:
    print("/n1.Add task 2.View tasks 3.Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        task_name = input("Enter task name: ")
        task.append(task_name)
        print("Task added successfully!")
    elif choice == '2':
        if not task:
            print("No tasks available.")
        else:
            print("Tasks:")
            for idx, t in enumerate(task, 1):
                print(f"{idx}. {t}")
    elif choice == '3':
        print("Exiting the program. Goodbye!")
        break