import requests

base_url = "http://demo.codingnomads.co:8080/tasks_api/users"

user_id = 24993

response = requests.delete(
    f"{base_url}/{user_id}",
    timeout=15
)

print("Status code:", response.status_code)
print(response.text)