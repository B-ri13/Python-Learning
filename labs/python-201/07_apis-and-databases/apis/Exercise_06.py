'''

Create an application that interfaces with the user via the CLI - prompt the user with a menu such as:

Please select from the following options (enter the number of the action you'd like to take):
1) Create a new account (POST)
2) View all your tasks (GET)
3) View your completed tasks (GET)
4) View only your incomplete tasks (GET)
5) Create a new task (POST)
6) Update an existing task (PATCH/PUT)
7) Delete a task (DELETE)

It is your responsibility to build out the application to handle all menu options above.


'''
#
#
#

import requests

base_url = "http://demo.codingnomads.co:8080/tasks_api"

saved_id = input("Enter existing user ID, or press Enter: ")
user_id = int(saved_id) if saved_id else None

while True:
    print("\n--- Task Manager ---")
    print("1. Create a new account")
    print("2. View all your tasks")
    print("3. View completed tasks")
    print("4. View incomplete tasks")
    print("5. Create a new task")
    print("6. Update a task")
    print("7. Delete a task")
    print("8. Exit")

    choice = input("Select an option: ")

    if choice == "8":
        print("Goodbye!")
        break

    elif choice == "1":
        new_user = {
            "first_name": input("Enter first name: "),
            "last_name": input("Enter last name: "),
            "email": input("Enter email: ")
        }
        
        response = requests.post(f"{base_url}/users", json=new_user, timeout=15
        )
        
        if response.ok:
            user_id = response.json()["data"]["id"]
            print("Account created successfully!")
            print("Your user ID:",user_id)
        else:
            print("Error:", response.text)
            
    elif choice in ["2", "3", "4"]:
        if user_id is None:
            print("Please create or select an account first.")
            continue

        response = requests.get(
            f"{base_url}/tasks",
            params={"userId": user_id},
            timeout=15
        )

        if response.ok:
            tasks = response.json()["data"] or []

            for task in tasks:
                if task["userId"] != user_id:
                    continue

                if choice == "3" and not task["completed"]:
                    continue

                if choice == "4" and task["completed"]:
                    continue

                print(task["id"], task["name"], task["completed"])

            if not tasks:
                print("No tasks found.")

        else:
            print("Error:", response.text)
            
    elif choice == "5": 
        if user_id is None:
            print("Please create or select an account first.")
            continue

        new_task = {
            "userId": user_id,
            "name": input("Enter task name: "),
            "description": input("Enter task description: "),
            "completed": False
        }

        response = requests.post(f"{base_url}/tasks", json=new_task, timeout=15)

        if response.ok:
            print("Task created successfully!")
            print(response.json()["data"])
        else:
            print("Error:", response.text)
            
    elif choice == "6":
        if user_id is None:
            print("Please Select and account first.")
            continue
        
        task_id = int(input("Enter task ID: "))
        
        # Check if the task belongs to the user
        response = requests.get(f"{base_url}/tasks/{task_id}", timeout=15)
        
        task = response.json().get("data") if response.ok else None
        
        if not task or task["userId"] != user_id:
            print("Task not found in your account.")
            continue
        
        updated_task = {
            "userId": user_id,
            "name": input("Enter new task name: "),
            "description": input("Enter new description: "),
            "completed": input("Completed? (y/n): ").lower() == "y"
        }
        
        response = requests.put(f"{base_url}/tasks/{task_id}", json=updated_task, timeout=15)
        
        if response.ok:
            print("Task updated successfully!")
        else:
            print("Error:", response.text)
            
    elif choice == "7":
        if user_id is None:
            print("Please select an account first.")
            continue

        task_id = int(input("Enter task ID: "))

        # Check if the task belongs to the user
        response = requests.get(
            f"{base_url}/tasks/{task_id}",
            timeout=15
        )

        task = response.json().get("data") if response.ok else None

        if not task or task["userId"] != user_id:
            print("Task not found in your account.")
            continue

        confirm = input("Delete this task? (y/n): ")

        if confirm.lower() == "y":
            response = requests.delete(
                f"{base_url}/tasks/{task_id}",
                timeout=15
            )

            if response.ok:
                print("Task deleted successfully!")
            else:
                print("Error:", response.text)
        else:
            print("Deletion cancelled.")
    else:
        print("Option not implemented yet.")