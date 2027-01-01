'''
Write a program that makes a PUT request to update your user information to a new first_name, last_name and email.

Again make a GET request to confirm that your information has been updated.

'''
#
#
#

import requests
from pprint import pprint

url = "http://demo.codingnomads.co:8080/tasks_api/users"

user_id = int(input("Enter your user ID: "))

# Updated user information
updated_user = {
    "first_name": "Jane",
    "last_name": "Doe",
    "email": "jane.doe@example.com"
}

# Send PUT request
response = requests.put(
    f"{url}/{user_id}", 
    json=updated_user, 
    timeout=15
)

response.raise_for_status()  # Raise an error if the request was unsuccessful

# Confirm the changes
response = requests.get(f"{url}/{user_id}", timeout=15)
response.raise_for_status()  # Raise an error if the request was unsuccessful

pprint(response.json())