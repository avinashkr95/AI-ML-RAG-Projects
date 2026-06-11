import os

# File to store task
FILE_NAME = "tasks.txt"

# Load file from file
def load_tasks():
    tasks = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file: # r is for reading a file
            for line in file:
                task_id, title, status = line.strip().split(" | ")
                tasks[int(task_id)] = {"title": title, "status": status}
    return tasks

# Save task to file
def save_task(tasks):
    with open(FILE_NAME, "w") as file: # w is for writing in a file
        for task_id, task in tasks.items():
            file.write(f"{task_id} | {task["title"]} | {task["status"]}\n")
            
# Add a new task
def add_task(tasks):
    title = input("Enter task tile: ")
    task_id = max(tasks.keys(), default=0) + 1
    tasks[task_id] = {"title": title, "status": "incomplete"}
    print(f"Task '{title}' is added.")
    
# view all the task
def view_tasks(tasks): 
    if not tasks:
        print("No tasks available.")
    else:
        for task_id, task in tasks.items():
            print(f"[{task_id}] {task['title']} - {task["status"]}")
            
# Matk task to complete
def mark_task_complete(tasks):
    task_id = int(input("Enter Task ID to mark as complete: "))
    if task_id in tasks:
        tasks[task_id]["status"] = "complete"
        print(f"Task '{tasks[task_id]['title']}' marked as complete.")
    else:
        print("Task ID not found.")
        
# Delete a taks
def delete_task(tasks):
    task_id = int(input("Enter Task ID to Delete: "))
    if task_id in tasks:
        deleted_task = tasks.pop(task_id)
        print(f"Task '{deleted_task['title']}' deleted.")
    else:
        print("Task ID not found.")
        
# Main Menu
def main():
    tasks = load_tasks()
    while True:
        print("\nTaks Manager Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as complete")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_task_complete(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_task(tasks)
            print("Good Bye.")
            break
        else:
            print("Invalid Choice. Please try again.")

if __name__ == "__main__":
    main()
            