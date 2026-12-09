import requests

url = "https://api.agify.io/?name=michael"

response = requests.get(url)
data = response.json()

print(f"Name: {data['name']}")
print(f"Predicted age: {data['age']}")
print(f"Birthday: {data.get('birthday', 'Not available')}")