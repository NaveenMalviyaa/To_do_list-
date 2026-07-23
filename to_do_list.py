import json
import os
from datetime import datetime
from tabulate import tabulate
from collections import defaultdict
from colorama import Fore,Style,init

# initialize colorama
init(autoreset=True)

FILE_NAME = "task.json"

def load_task():
    if not os.path.exists(FILE_NAME):
        return []
    
    try:
        with open(FILE_NAME,"r") as file:
            return json.load(file)
    except:
        return []
    
def save_tasks(tasks):
    with open(FILE_NAME,"w") as file:
        json.dump(tasks,file,indent=4)

def generate_id(tasks):
    if len(tasks) == 0:
        return 1
    return tasks[-1]["id"] + 1

def add_tasks(tasks):
    print(Fore.CYAN + "\n========== ADD TASK ==========\n")
    title = input("Enter tasks Title:").strip()
    if title == "":
        print("Task Title cannot be empty !")
        return 
    description = input("Enter Description :").strip()

    print("\nCategories")
    print("1. Work")
    print("2. Personal")
    print("3. Urgent")

    choice = input("Select Category :")

    categories = {
        "1":"Work",
        "2":"Personal",
        "3":"urgent"
    }

    if choice not in categories:
        print("Invalid Category.")
        return 
    
    now = datetime.now()

    task = {
        "id": generate_id(tasks),
        "title":title,
        "description":description,
        "category":categories[choice],
        "date":now.strftime("%d-%m-%Y"),
        "time":now.strftime("%H:%M:%S"),
        "completed":False

    }

    tasks.append(task)
    save_tasks(tasks)
    print(Fore.GREEN + "✔ Task Added Successfully.")


def view_tasks(tasks):
    print(Fore.CYAN + "\n========== VIEW TASK ==========\n")

    # check weather task list is empry.
    if len(tasks) == 0:
        print(Fore.RED + "✘ Task Not Found.")
        return
    
    table = []
    # ready every task one by one
    for task in tasks:
        # convert boolean status into readable text.
        if task["completed"]:
            status = Fore.GREEN+"✔ Completed" + Style.RESET_ALL
        else:
            status = Fore.RED+"✘ Pending"+Style.RESET_ALL
        
        # Store one row of data.
        table.append([
            task["id"],
            task["title"],
            task["description"],
            task["category"],
            task["date"],
            task["time"],
            status
        ])

    # Display data in table.
    print(tabulate(
        table,
        headers=[
                "ID","Title","Description","Category","Date","Time","Status"
            ],
        tablefmt= "fancy_grid"

    ))

def statistics(tasks):
    print(Fore.CYAN + "\n========== TASK STATISTICS ==========\n")

    total = len(tasks)
    completed = 0
    # count completed task
    for task in tasks:
        if task["completed"]:
            completed += 1
    pending = total - completed

    # avoid division by zero
    if total == 0:
        percentage = 0
    else:
        percentage = (completed/total)*100
    
    print(Fore.WHITE + f"Total Tasks      : {total}")
    print(Fore.GREEN + f"Completed Tasks  : {completed}")
    print(Fore.YELLOW + f"Pending Tasks    : {pending}")
    print(Fore.BLUE + f"Completion       : {percentage:.2f}%")


def completed_task(tasks):
    print(Fore.CYAN + "\n========== COMPLETED TASK ==========\n")
    #  check if tasks list is empty
    if len(tasks) == 0:
        print("No Tasks Available.")
        return 
    try:
        task_id = int(input("Enter Task ID:"))
    except ValueError:
        print("Invalid Task ID")
        return 

    # search task id
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"] == "✔ Completed":
                print("Task is already completed.")
                return 
            task["completed"] = True

            save_tasks(tasks)
            print("Task Completed Succefully.")
            return 
    print(Fore.RED + "✘ Task ID Not Found.")


# ------------------search task-----------------------
def search_task(tasks):
    print(Fore.CYAN + "\n========== SEARCH TASK ==========\n")
    if len(tasks) == 0:
        print("No Tasks Available.")
        return
    
    keyword = input("Enter keyword(Title/Description):").lower()

    table = []

    for task in tasks:
        title = task["title"].lower()
        description = task["description"].lower()
        # match keyword
        if keyword in title or keyword in description:
            status  = "✔ Completed" if task["completed"] else +"✘ Pending" 
            
            table.append([
                task["id"],
                task["title"],
                task["description"],
                task["category"], 
                task["date"],
               	status
            ])
        
    if len(table) == 0:
        print("No Matching Task Found.")
    else:
        print(tabulate(
            table,
            headers=[
                "ID","Title","Description","Category","Date","Status"
            ],
            tablefmt= "fancy_grid"

        ))


# ----------------------edit_task-----------------------------
def edit_task(tasks):
    print(Fore.CYAN + "\n========== EDIT TASK ==========\n")

    if len(tasks) == 0:
        print("No Tasks Available.")
        return
    
    try:
        task_id = int(input("Enter Task ID:"))
    except ValueError:
        print("Invalid Task ID.")
        return 
    
    for task in tasks:

        if task["id"] == task_id:

            print(f"Current Title : {task['title']}")
            print(f"Current Description : {task['description']}")
            print(f"Current Category : {task['category']}")
            
            title = input("New Title(press enter to keep old):").strip()

            if title != "":
                task["title"] = title
            
            description = input("New Description(press enter to keep old):").strip()
            if description != "":
                task["description"] = description

            print("\nCategories")
            print("1. Work")
            print("2. Personal")
            print("3. Urgent")

            choice = input("Choose Category(pess enter to keep old):")

            categories = {
                "1": "Work",
                "2": "Personal",
                "3": "Urgent"
            }

            if choice in categories:
                task["category"] = categories[choice]

            save_tasks(tasks)

            print(Fore.GREEN + "✔ Task Updated Successfully.")

            return

    print(Fore.RED + "✘ Task Not Found.")



# ----------------------task-delete--------------
def delete(tasks):
    print(Fore.CYAN + "\n========== DELETE TASK ==========\n")
    if len(tasks) == 0:
        print("No Task Available.")

    try:
        task_id = int(input("Enter Task ID : "))
    except ValueError:
        print("Invalid ID.")
        return
    
    for task in tasks:
        if task["id"] == task_id:
            confirm = input("Delete this task? (y/n): ").lower()
            if confirm == "y":
                tasks.remove(task)
                save_tasks(tasks)
                print(Fore.GREEN + "✔ Task Deleted Successfully.")
            else:
                print(Fore.YELLOW + "Deletion Cancelled.")
            return 
    print(Fore.RED + "✘ Task Not Found.")


# -----------------------view category-----------------------
def view_category(tasks):
    print(Fore.CYAN + "\n========== VIEW BY CATEGORY ==========\n")
    if len(tasks) == 0:
        print("No Task Available.")
        return
     
    print("1. Work")
    print("2. Personal")
    print("3. Urgent")

    choice = input("Choose Category : ")

    categories = {
        "1": "Work",
        "2": "Personal",
        "3": "Urgent"
    }
    if choice not in categories:
        print("Invalid Category.")
        return

    selected = categories[choice]

    table = []

    for task in tasks:

        if task["category"] == selected:

            status = "✔ Completed" if task["completed"] else "✘ Pending"

            table.append([
                task["id"],
                task["title"],
                task["date"],
                status
            ])

    if len(table) == 0:

        print("No Task Found.")

    else:

        print(tabulate(
            table,
            headers=["ID", "Title", "Date", "Status"],
            tablefmt="fancy_grid"
        ))
       

# ----------------------menu-------------------------
def menu():
    tasks = load_task()

    while(True):

        print(Fore.CYAN + "=" * 40)
        print(Fore.CYAN + "      PERSONAL TO-DO LIST")
        print(Fore.CYAN + "=" * 40)

        print(Fore.GREEN + "1. Add Task")
        print(Fore.GREEN + "2. View Tasks")
        print(Fore.GREEN + "3. Complete Task")
        print(Fore.GREEN + "4. Edit Task")
        print(Fore.GREEN + "5. Delete Task")
        print(Fore.GREEN + "6. Search Task")
        print(Fore.GREEN + "7. View By Category")
        print(Fore.GREEN + "8. Statistics")
        print(Fore.RED + "9. Exit")

        

        choice = input("\nEnter choice:")

        if choice == "1":
            add_tasks(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            completed_task(tasks)

        elif choice == "4":
            edit_task(tasks)

        elif choice == "5":
            delete(tasks)

        elif choice == "6":
            search_task(tasks)

        elif choice == "7":
            view_category(tasks)

        elif choice == "8":
            statistics(tasks)

        elif choice == "9":
            print(Fore.MAGENTA + "Thank You For Using Personal To-Do List")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    menu()

 


