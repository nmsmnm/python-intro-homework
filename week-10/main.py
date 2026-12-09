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


def main():
    records = fetch_data()
    print(f"Countries fetched: {len(records)}")


if __name__ == "__main__":
    main()