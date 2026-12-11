
import csv
import json
import requests
from dotenv import load_dotenv
import os

# --------------------------------
# 1. Load environment variables
# --------------------------------

load_dotenv()

API_KEY = os.getenv("API_KEY")

if API_KEY:
    print("API Key loaded successfully")
else:
    print("API Key not found")


# --------------------------------
# 2. Read employees.csv
# --------------------------------


employees = []


employees = []

with open("employees.csv", "r", newline="", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    # Clean column names
    reader.fieldnames = [
        name.strip() for name in reader.fieldnames
    ]

    print("CSV Columns:", reader.fieldnames)

    for row in reader:

        # Ignore empty rows
        if not any(row.values()):
            continue

        # Clean values safely
        row = {
            key.strip(): (value or "").strip()
            for key, value in row.items()
            if key is not None
        }

        # Convert data types
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])

        employees.append(row)

print("Rows read:", len(employees))

# --------------------------------
# 3. Write employees.json
# --------------------------------

with open("employees.json", "w", encoding="utf-8") as file:

    json.dump(employees, file, indent=4)

print("employees.json created")


# --------------------------------
# 4. Create high_earners.csv
# --------------------------------

high_earners = [
    employee for employee in employees
    if employee["salary"] > 50000
]

with open("high_earners.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["id", "name", "department", "salary", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


# --------------------------------
# 5. GET API data
# --------------------------------

url = "https://jsonplaceholder.typicode.com/users"

try:

    response = requests.get(url, timeout=5)

    response.raise_for_status()

    users = response.json()

    print("\nFirst 3 API Users:")

    for user in users[:3]:

        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )

    # Parse nested JSON using get()

    user_details = []

    for user in users:

        address = user.get("address", {})
        geo = address.get("geo", {})
        company = user.get("company", {})

        details = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
            "latitude": geo.get("lat"),
            "longitude": geo.get("lng"),
            "company": company.get("name")
        }

        user_details.append(details)

    # Save nested JSON result

    with open("users.json", "w", encoding="utf-8") as file:

        json.dump(user_details, file, indent=4)

    print("\nusers.json created successfully")


except requests.exceptions.Timeout:

    print("Error: API request timed out")


except requests.exceptions.ConnectionError:

    print("Error: Connection failed")


except requests.exceptions.HTTPError as error:

    print("HTTP Error:", error)


except requests.exceptions.RequestException as error:

    print("API Error:", error)


# --------------------------------
# 6. Handle 404 error
# --------------------------------

try:

    error_url = "https://jsonplaceholder.typicode.com/users/9999"

    error_response = requests.get(error_url, timeout=5)

    if error_response.status_code == 404:

        print("/users/9999 -> 404 Not found")

    else:

        error_response.raise_for_status()

except requests.exceptions.Timeout:

    print("404 request timed out")

except requests.exceptions.ConnectionError:

    print("404 request connection failed")

except requests.exceptions.RequestException as error:

    print("Request error:", error)


print("\nTask 02 completed successfully!")
