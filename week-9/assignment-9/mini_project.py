import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found.")
    exit()

url = "https://api.restcountries.com/countries/v5"
headers = {"Authorization": f"Bearer {API_KEY}"}

all_countries = []
offset = 0
more = True

try:
    while more:
        params = {
            "response_fields": "names.common,capitals,region,population",
            "limit": 100,
            "offset": offset
        }

        response = requests.get(
            url, headers=headers, params=params, timeout=15
        )

        if response.status_code != 200:
            print(f"Error: HTTP status code {response.status_code}")
            exit()

        data = response.json()["data"]

        all_countries.extend(data["objects"])

        more = data["meta"]["more"]
        offset += 100

except requests.exceptions.RequestException:
    print("Error: Could not connect to the API.")
    exit()

countries = []

for item in all_countries:
    capitals = item.get("capitals") or []

    if capitals:
        capital = capitals[0].get("name") or "N/A"
    else:
        capital = "N/A"

    country = {
        "name": item.get("names", {}).get("common", "N/A"),
        "capital": capital,
        "region": item.get("region") or "N/A",
        "population": item.get("population") or 0
    }

    countries.append(country)


def print_country(country):
    print(
        f"{country['name']} — "
        f"Capital: {country['capital']} | "
        f"Region: {country['region']} | "
        f"Population: {country['population']:,}"
    )


while True:
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")

    choice = input("Choose an option (1-3): ")

    if choice == "1":
        search = input("Search: ").strip().lower()

        matches = [
            country for country in countries
            if search in country["name"].lower()
        ]

        if matches:
            for country in matches:
                print_country(country)
        else:
            print("No countries found.")

    elif choice == "2":
        region = input("Enter region: ").strip().lower()

        matches = [
            country for country in countries
            if country["region"].lower() == region
        ]

        matches.sort(
            key=lambda country: country["population"],
            reverse=True
        )

        if matches:
            for country in matches:
                print_country(country)
        else:
            print("No countries found in this region.")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1, 2, or 3.")