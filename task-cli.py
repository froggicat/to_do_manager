from datetime import datetime
import json

with open("tasks.json", "r") as file:
    all_tasks = json.load(file)

def add(desc): 
    now_string = datetime.now().strftime("%d/%m/%Y %H:%M") 

    task = {
        "id" : len(all_tasks),
        "description" : desc,
        "status" : "todo",
        "createdAt" : now_string,
        "updatedAt" : now_string
    }

    all_tasks.append(task)

    with open("tasks.json", "w") as file:
        json.dump(all_tasks, file, indent=4)

    return(f"Task added successfully ID:{task["id"]}")

def update(task_id, new_desc):
    now_string = datetime.now().strftime("%d/%m/%Y %H:%M") 
    
    task_to_update = all_tasks[task_id] 
    task_to_update["description"] = new_desc
    task_to_update["updatedAt"] = now_string


    with open("tasks.json", "w") as file:
        json.dump(all_tasks, file, indent=4)

def delete(task_id):
    all_tasks.pop(task_id)
    with open("tasks.json", "w") as file:
        json.dump(all_tasks, file, indent=4)

def change_status(task_id, new_status):
    task_to_update = all_tasks[task_id]
    task_to_update["status"] = new_status

    with open("tasks.json", "w") as file:
        json.dump(all_tasks, file, indent=4)

def list():
    for i in range(0, len(all_tasks)):
        print(all_tasks[i]["description"])

def list_done():
    for i in range(0, len(all_tasks)):
        if all_tasks[i]["status"] == "done":
            print(all_tasks[i]["description"])

def list_todo():
    for i in range(0, len(all_tasks)):
        if all_tasks[i]["status"] == "todo":
            print(all_tasks[i]["description"])

def list_in_progress():
    for i in range(0, len(all_tasks)):
        if all_tasks[i]["status"] == "in-progress":
            print(all_tasks[i]["description"])