import argparse

import requests

from classes.brewery import Brewery

parser = argparse.ArgumentParser()
parser.add_argument("--city", help="nazwa miasta, np. --city=Berlin")
args = parser.parse_args()

url = "https://api.openbrewerydb.org/v1/breweries?per_page=20"

if args.city is not None:
    url = url + "&by_city=" + args.city

response = requests.get(url)
data = response.json()

breweries: list[Brewery] = []
for item in data:
    brewery = Brewery(
        id=item["id"],
        name=item["name"],
        brewery_type=item["brewery_type"],
        address_1=item.get("address_1"),
        address_2=item.get("address_2"),
        address_3=item.get("address_3"),
        city=item.get("city"),
        state_province=item.get("state_province"),
        postal_code=item.get("postal_code"),
        country=item.get("country"),
        longitude=item.get("longitude"),
        latitude=item.get("latitude"),
        phone=item.get("phone"),
        website_url=item.get("website_url"),
        state=item.get("state"),
        street=item.get("street"),
    )
    breweries.append(brewery)

for brewery in breweries:
    print(brewery)
    print()
