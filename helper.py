import requests, csv, os
from colorama import Fore, Back, Style

def get_companies(page=0, page_length=10, source="D3"):
    data = {
        "Segment":-1,
        "Tags":-1,
        "Alphabet":-1,
        "Page":page,
        "NumberShow":page_length,
        "lang":"en",
        "BusinessPark":source
    }
    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }
    resp = requests.post(
        "https://dubaidesigndistrict.com/list/SearchFeature/ListCompanies",
        data=data,
        headers=headers
    )
    resp_data = resp.json().get("Accounts")

    # format data
    data = []
    for comp in resp_data:
        data.append({
            "Id": comp.get("Id"),
            "Name": comp.get("Name"),
            "BusinessPark": comp.get("BusinessPark"),
            "Profile": comp.get("Profile"),
            "Phone": comp.get("Phone"),
            "Email": comp.get("Email"),
            "Website": comp.get("Website"),
            "Segments": " | ".join(comp.get("Segments")),
            "Locations": " | ".join([
                f"Floor{loc.get("FloorNo", "")}, OfficeNo {loc.get("OfficeNo", "")}, {loc.get("Dubai Internet City Head Office", "")}, {loc.get("BusinessPark", "")}, {loc.get("BuildingName")}"
                for loc in comp.get("Locations")
            ])
        })
    return data

def get_recorded_companies(file_path="result.csv"):
    # Get recorded companies data from csv
    company_ids = set()
    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("Id"):  # skip empty rows
                company_ids.add(row["Id"].strip())
    return company_ids



def write_to_csv(file_name="result.csv", data_to_write=[]):
    # Check if the file is new or empty to decide whether to write the header.
    write_header = not os.path.exists(file_name) or os.path.getsize(file_name) == 0

    fieldnames = ["Id", "Name", "BusinessPark", "Profile", "Phone", "Email", "Website", "Segments", "Locations"]
    try:
        with open(file_name, 'a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)

            if write_header:
                writer.writeheader()

            writer.writerows(data_to_write)
            print(f"Successfully wrote {len(data_to_write)} rows to {file_name}")
    except IOError as e:
        print(f"I/O error while writing to {file_name}: {e}")