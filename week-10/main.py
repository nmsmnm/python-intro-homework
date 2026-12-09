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


def main():
    records = fetch_data()
    countries = process_data(records)

    print(f"Countries fetched: {len(records)}")
    print(f"Countries processed: {len(countries)}")

    for country in countries[:5]:
        print(country)


if __name__ == "__main__":
    main()