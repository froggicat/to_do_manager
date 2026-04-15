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