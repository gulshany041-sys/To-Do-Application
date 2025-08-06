tasks = []
choices=["0","1","2","3","delete","add","create","view"]

def load_tasks():
    try:
        with open("tasks.txt", "r") as f:
            for line in f:
                tasks.append(line.strip())  # Remove newline character
    except FileNotFoundError:
        open("tasks.txt", "w").close()  # Create an empty file if not exists

load_tasks()

def save_tasks():
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(task + "\n")


def create_list():
    while True:
        task = input("Enter task (type 'exit' to stop): ").lower()
        if task in ["exit", "0"]:
            print("Exiting task creation.")
            break
        tasks.append(task)
    save_tasks()

def todo():
    if not tasks:
        print("No tasks in the list yet.")
    else:
        for i, item in enumerate(tasks, start=1):
            print(f"{i}. {item}")


def to_delete():
    while True:
        element_delete = input("Which task do you want to delete (type 'exit' to stop): ").lower()
        if element_delete in ["exit", "0"]:
            break
        if element_delete in tasks:
            tasks.remove(element_delete)
            print(f"{element_delete}' removed.")
        else:
            print(f"Task '{element_delete}' not found.")
    save_tasks()


def add_tasks():
    while True:
        element_add = input("Which task do you want to add (type 'exit' to stop): ").lower()
        if element_add in ["exit", "0"]:
            break
        tasks.append(element_add)
    save_tasks()

                                                          
print('What are we gonna do today\nTo create list enter create or 0\nTo add a element enter add or 2\nTo delete an element enter delete or 0\nTo view the list enter view or 4')
while True:
        
            select_operation =input("Create List or Something Else: ").lower()
            if select_operation == "0" or select_operation == "create":
                create_list()

            elif select_operation == "1" or select_operation == "add":
                 add_tasks()

            elif select_operation == "2" or select_operation == "delete":
                 to_delete()

            elif select_operation == "4" or select_operation == "view":
                 todo()
            else:
                print("Invalid Input")