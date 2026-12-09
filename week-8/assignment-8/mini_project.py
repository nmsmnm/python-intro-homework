import csv

clean_data = []
skipped_rows = []
rows_attempted = 0

try:
    with open("../data/messy_data.csv", "r") as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=1):
            rows_attempted += 1

            if None in row:
                skipped_rows.append(
                    f"Row {row_number}: extra column detected — skipped"
                )
                continue

            try:
                name = row["name"]
                category = row["category"]
                amount = row["amount"]

                if not name or not category:
                    raise ValueError("missing name or category")

                if amount is None:
                    amount = ""

                amount = float(amount)

                clean_data.append({
                    "name": name,
                    "category": category,
                    "amount": amount
                })

            except ValueError as e:
                skipped_rows.append(
                    f"Row {row_number}: ValueError — {e}"
                )

            except KeyError as e:
                skipped_rows.append(
                    f"Row {row_number}: KeyError — {e}"
                )

except FileNotFoundError:
    print("Error: messy_data.csv was not found.")
    exit()

print("=== CSV Report ===")
print(f"Rows attempted:  {rows_attempted}")
print(f"Rows parsed:     {len(clean_data)}")
print(f"Rows skipped:    {len(skipped_rows)}")

print("\nSkipped rows:")
for error in skipped_rows:
    print(f"  {error}")

print("\nClean data:")
for row in clean_data:
    print(f"  {row['name']} | {row['category']} | ${row['amount']:.2f}")