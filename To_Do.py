# To-Do List Project 
task_List = []
def add_task():
    task = input("Enter a task to be added : ")
    task_List.append(task)
    print(f"Task-'{task}'- added!")
def load_tasks():
    try:
        with open("tasks.txt", "r") as f:
            for line in f:
                task_List.append(line.strip())
    except FileNotFoundError:
        pass
def view_tasks():
    print("TO-DO LIST :-")
    if not task_List:
        print("no tasks added!")
    else:
        for i,tasks in enumerate(task_List, start = 1):
            print(f"{i}. {tasks}")

def mark_done():
    view_tasks()
    
    try:
        task_no = int(input("Enter the task number which u completed : "))
        task_no -= 1
        if 0 <= task_no < len(task_List):
            task = task_List[task_no]
            task_List[task_no] += "--- done"
            print(f"yay! u completed {task} task")
        else:
            print("This task number does not exist!")
    except ValueError:
        print("Please enter the task number")

def dlt_task():
    view_tasks()
    try:
        task_no = int(input("Enter the task no to be deleted : "))
        task_no -= 1
        if 0 <= task_no < len(task_List):
            task = task_List.pop(task_no)
            print(f"{task} task removed ")
        else:
            print("This task number does not exist!")
    except ValueError:
        print("Please enter the task number")

def Exit():                         # this function is to save the tasks into the file
    with open("tasks.txt","w") as f:
        for tasks in task_List:
            f.write(tasks.strip() + "\n")
            
load_tasks()          
while True:
    print("Choose any option from below: ")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete a Task")
    print("5. Exit")
    try:
        choice = int(input("Enter your choice : "))
    except ValueError:
        print("You have entered an invalid choice. PLease enter a choice between 1-5 only.")
        continue

    if choice == 1:
        add_task()
    elif choice == 2:
        view_tasks()
    elif choice == 3:
        mark_done()
    elif choice == 4:
         dlt_task()
    elif choice == 5:
        Exit()  
        break
    else:
        print("Invalid choice")
