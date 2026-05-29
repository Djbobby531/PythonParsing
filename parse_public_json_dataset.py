#!/usr/bin/env python3
"""
Fetch and parse a public JSON dataset.

Dataset:
    DummyJSON users API: https://dummyjson.com/users

Purpose:
    This script downloads sample user records, extracts several fields from
    multiple records, and prints the results in a readable console format.

How to run:
    python3 parse_public_json_dataset.py
"""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


DATASET_URL = "https://dummyjson.com/users"
RECORD_LIMIT = 10


def fetch_json(url):
    """Download JSON from the provided URL and return it as Python data."""
    request = Request(url, headers={"User-Agent": "python-json-parser/1.0"})

    with urlopen(request, timeout=15) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return json.loads(response.read().decode(charset))


def extract_user_fields(dataset, limit):
    """Extract selected fields from user records in the dataset."""
    users = dataset.get("users", [])

    extracted_records = []
    for user in users[:limit]:
        company = user.get("company") or {}
        extracted_records.append(
            {
                "full_name": f"{user.get('firstName', '')} {user.get('lastName', '')}".strip(),
                "email": user.get("email", "N/A"),
                "phone": user.get("phone", "N/A"),
                "company": company.get("name", "N/A"),
            }
        )

    return extracted_records


def print_records(records):
    """Print extracted user fields in a readable table-like format."""
    if not records:
        print("No user records were found in the dataset.")
        return

    print(f"Extracted {len(records)} user records from {DATASET_URL}\n")

    for index, record in enumerate(records, start=1):
        print(f"Record {index}")
        print(f"  Name:    {record['full_name']}")
        print(f"  Email:   {record['email']}")
        print(f"  Phone:   {record['phone']}")
        print(f"  Company: {record['company']}")
        print()


def main():
    """Fetch, parse, extract, and print selected public JSON data."""
    try:
        dataset = fetch_json(DATASET_URL)
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as error:
        print(f"Failed to fetch or parse JSON data: {error}")
        return

    records = extract_user_fields(dataset, RECORD_LIMIT)
    print_records(records)


if __name__ == "__main__":
    main()
