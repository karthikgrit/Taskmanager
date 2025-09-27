import os
import hashlib
import json
import uuid

USERS_FILE = 'users.json'
TASKS_FOLDER = 'tasks'

# Ensure the tasks folder exists
if not os.path.exists(TASKS_FOLDER):
    os.makedirs(TASKS_FOLDER)

# Utility to hash passwords
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Load users data (username -> hashed password)
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

# Save users data
def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f)

# Register new user
def register():
    users = load_users()
    username = input("Enter a new username: ").strip()
    if username in users:
        print("Username already exists.")
        return None
    password = input("Enter a password: ").strip()
    hashed = hash_password(password)
    users[username] = hashed
    save_users(users)
    print("Registration successful.")
    return username

# Login existing user
def login():
    users = load_users()
    username = input("Enter your username: ").strip()
    if username not in users:
        print("Username not found.")
        return None
    password = input("Enter your password: ").strip()
    hashed = hash_password(password)
    if users.get(username) == hashed:
        print(f"Welcome {username}!")
        return username
    else:
        print("Invalid password.")
        return None

# Load tasks for user
def load_tasks(username):
    filepath = os.path.join(TASKS_FOLDER, f"{username}.json")
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return []

# Save tasks for user
def save_tasks(username, tasks):
    filepath = os.path.join(TASKS_FOLDER, f"{username}.json")
    with open(filepath, 'w') as f:
        json.dump(tasks, f)

# Add a task
def add_task(username):
    tasks = load_tasks(username)
    description = input("Enter task description: ").strip()
    task_id = str(uuid.uuid4())  # Unique task ID
    task = {"id": task_id, "description": description, "status": "Pending"}
    tasks.append(task)
    save_tasks(username, tasks)
    print(f"Task added successfully with ID: {task_id}")

# View tasks
def view_tasks(username):
    tasks = load_tasks(username)
    if not tasks:
        print("No tasks found.")
        return
    print(f"\nTasks for {username}:")
    for t in tasks:
        print(f"ID: {t['id']} | Description: {t['description']} | Status: {t['status']}")

# Mark task as completed
def mark_task_completed(username):
    tasks = load_tasks(username)
    task_id = input("Enter task ID to mark as completed: ").strip()
    for t in tasks:
        if t['id'] == task_id:
            t['status'] = 'Completed'
            save_tasks(username, tasks)
            print("Task marked as completed.")
            return
    print("Task ID not found.")

# Delete a task
def delete_task(username):
    tasks = load_tasks(username)
    task_id = input("Enter task ID to delete: ").strip()
    new_tasks = [t for t in tasks if t['id'] != task_id]
    if len(new_tasks) == len(tasks):
        print("Task ID not found.")
        return
    save_tasks(username, new_tasks)
    print("Task deleted successfully.")

# Main menu
def menu(username):
    while True:
        print(f"""
Task Manager - User: {username}
1. Add a Task
2. View Tasks
3. Mark Task as Completed
4. Delete a Task
5. Logout
""")
        choice = input("Enter your choice: ").strip()
        if choice == '1':
            add_task(username)
        elif choice == '2':
            view_tasks(username)
        elif choice == '3':
            mark_task_completed(username)
        elif choice == '4':
            delete_task(username)
        elif choice == '5':
            print(f"Goodbye, {username}!")
            break
        else:
            print("Invalid option. Please try again.")

# Entry point of the program
def main():
    print("Welcome to the Task Manager")
    while True:
        print("""
1. Register
2. Login
3. Exit
""")
        choice = input("Choose an option: ").strip()
        if choice == '1':
            user = register()
            if user:
                menu(user)
        elif choice == '2':
            user = login()
            if user:
                menu(user)
        elif choice == '3':
            print("Exiting program.")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()