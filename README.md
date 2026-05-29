# Python JSON Parsing Script

This project contains a Python script that fetches a publicly available JSON
dataset and extracts selected fields from multiple records.

## Dataset

The script uses the DummyJSON users API:

```text
https://dummyjson.com/users
```

## What It Does

`parse_public_json_dataset.py` downloads sample user data, parses the JSON
response, and prints these fields from the first 10 records:

- Full name
- Email
- Phone number
- Company name

## How To Run

From this project folder, run:

```bash
python3 parse_public_json_dataset.py
```

No extra Python packages are required because the script only uses the Python
standard library.

## Expected Output

The script prints readable records like this:

```text
Record 1
  Name:    Emily Johnson
  Email:   emily.johnson@x.dummyjson.com
  Phone:   +81 965-431-3024
  Company: Dooley, Kozey and Cronin
```
