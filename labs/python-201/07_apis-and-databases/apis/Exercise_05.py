'''
Write a program that makes a DELETE request to remove the user your create in a previous example.

Again, make a GET request to confirm that information has been deleted.

'''
#
#
#

import requests

url = "http://demo.codingnomads.co:8080/tasks_api/users"

user_id = 25019

# Delete the user
response = requests.delete(f"{url}/{user_id}", timeout=15)
response.raise_for_status()  # Raise an error if the request was unsuccessful

print("Delete status:" , response.status_code)

# Confirm the user was deleted
response = requests.get(f"{url}/{user_id}", timeout=15)

print("Get status:", response.status_code)
print(response.text)
