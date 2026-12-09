import requests

url = "https://api.agify.io/?name=michael"

response = requests.get(url)

print(f"Status code: {response.status_code}")
print(f"Response: {response.json()}")