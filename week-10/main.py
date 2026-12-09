import os
import requests

API_URL = "https://api.restcountries.com/countries/v5"


def fetch_data(region=None):
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("Error: API key not found.")
        return []

    headers = {"Authorization": f"Bearer {api_key}"}

    url = API_URL

    if region:
        url = f"{API_URL}/region/{region}"

    all_records = []
    offset = 0
    more = True

    while more:
        params = {
            "response_fields": "names.common,capitals,region,population",
            "limit": 100,
            "offset": offset
        }

        try:
            response = requests.get(
                url,
                headers=headers,
                params=params,
                timeout=15
            )
            response.raise_for_status()

        except requests.exceptions.RequestException as error:
            print(f"API request failed: {error}")
            return []

        data = response.json()["data"]

        all_records.extend(data["objects"])
        more = data["meta"]["more"]
        offset += 100

    return all_records


def process_data(records):
    countries = []

    for record in records:
        names = record.get("names") or {}
        capitals = record.get("capitals") or []

        if capitals:
            capital = capitals[0].get("name") or "N/A"
        else:
            capital = "N/A"

        country = {
            "name": names.get("common") or "N/A",
            "capital": capital,
            "region": record.get("region") or "N/A",
            "population": record.get("population") or 0
        }

        countries.append(country)

    return countries


def search_by_name(countries, search):
    return [
        country for country in countries
        if search.lower() in country["name"].lower()
    ]


def filter_by_region(countries, region):
    results = [
        country for country in countries
        if country["region"].lower() == region.lower()
    ]

    return sorted(
        results,
        key=lambda country: country["population"],
        reverse=True
    )


def display_results(results):
    if not results:
        print("No countries found.")
        return

    for country in results:
        print(
            f"{country['name']} | "
            f"Capital: {country['capital']} | "
            f"Region: {country['region']} | "
            f"Population: {country['population']:,}"
        )

    print(f"\nTotal results: {len(results)}")


def main():
    records = fetch_data()

    if not records:
        print("No data available. Please try again later.")
        return

    countries = process_data(records)

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by country name")
        print("2. Filter by region")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search = input("Enter country name: ").strip()

            if not search:
                print("Please enter a country name.")
                continue

            results = search_by_name(countries, search)
            display_results(results)

        elif choice == "2":
            region = input("Enter region: ").strip()

            if not region:
                print("Please enter a region.")
                continue

            results = filter_by_region(countries, region)
            display_results(results)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()