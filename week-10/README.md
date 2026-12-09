# Country Explorer CLI

## Project Description

Country Explorer is a Python command-line application that
fetches country information from a public API. Users can
search for countries by name and filter countries by region.

## API Used

REST Countries API v5

https://api.restcountries.com/countries/v5

The application retrieves country names, capitals, regions,
and population data.

## Installation

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## API Key Setup

Create a free account on REST Countries and obtain an API key.

Set the environment variable:

```bash
export RESTCOUNTRIES_API_KEY="your_api_key"
```

The API key is not stored in the source code.

## How to Run

```bash
python3 main.py
```

## CLI Features

1. Search by country name using a case-insensitive partial match.
2. Filter countries by region and sort them by population.
3. Exit the application.

The program displays the country name, capital, region,
and population.

## Error Handling

The application handles network errors, unsuccessful HTTP
status codes, missing API keys, missing country information,
and invalid user input.

## Code Organization

- fetch_data(): Retrieves country data from the API.
- process_data(): Transforms JSON into a list of dictionaries.
- search_by_name(): Searches for matching country names.
- filter_by_region(): Filters and sorts countries by region.
- display_results(): Displays formatted results.
- main(): Controls the interactive menu.