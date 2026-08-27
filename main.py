import requests

response = requests.get("https://api.github.com")
print("Status Code:", response.status_code)
print("GitHub API is reachable!" if response.status_code == 200 else "Something went wrong.")
if response.status_code == 200:
    print("All systems operational.")