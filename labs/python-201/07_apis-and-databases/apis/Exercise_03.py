'''
Write the necessary code to make a POST request to:

    http://demo.codingnomads.co:8080/tasks_api/users

and create a user with your information.

Make a GET request to confirm that your user information has been saved.

'''
#
#
#

import requests
from pprint import pprint

url = "http://demo.codingnomads.co:8080/tasks_api/users"

# Create a new user
new_user = {
    "first_name": "John",
    "last_name": "Deer",
    "email": "john.deer@example.com"
}

# Send POST request
response = requests.post(url, json=new_user, timeout=15)
response.raise_for_status()  # Raise an error if the request was unsuccessful

# Get the new users ID
user_id = response.json()["data"]["id"]

print("User ID:", user_id)

# Confirm that the user was created
response = requests.get(f"{url}/{user_id}", timeout=15)
response.raise_for_status() 

pprint(response.json())