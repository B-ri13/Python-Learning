'''
Building on the previous example, create a list of all of the emails of the users and print
the list to the console.

'''
#
#
#

import requests
from pprint import pprint

url = "http://demo.codingnomads.co:8080/tasks_api/users"

response = requests.get(url, timeout=15)

users = response.json()["data"]

emails = []

for user in users: 
    emails.append(user["email"])

print(emails)

