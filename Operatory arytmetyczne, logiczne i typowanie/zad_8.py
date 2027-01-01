import argparse
import requests
from typing import Optional


class Brewery:
    def __init__(
        self,
        id: str,
        name: str,
        brewery_type: str,
        address_1: Optional[str],
        address_2: Optional[str],
        address_3: Optional[str],
        city: Optional[str],
        state_province: Optional[str],
        postal_code: Optional[str],
        country: Optional[str],
        longitude: Optional[str],
        latitude: Optional[str],
        phone: Optional[str],
        website_url: Optional[str],
        state: Optional[str],
        street: Optional[str],
    ) -> None:
        self.id = id
        self.name = name
        self.brewery_type = brewery_type
        self.address_1 = address_1
        self.address_2 = address_2
        self.address_3 = address_3
        self.city = city
        self.state_province = state_province
        self.postal_code = postal_code
        self.country = country
        self.longitude = longitude
        self.latitude = latitude
        self.phone = phone
        self.website_url = website_url
        self.state = state
        self.street = street

    def __str__(self) -> str:
        return (
            f"Browar: {self.name} (id: {self.id})\n"
            f"  Typ: {self.brewery_type}\n"
            f"  Adres: {self.address_1}\n"
            f"  Miasto: {self.city}\n"
            f"  Stan/prowincja: {self.state_province}\n"
            f"  Kod pocztowy: {self.postal_code}\n"
            f"  Kraj: {self.country}\n"
            f"  Współrzędne: {self.latitude}, {self.longitude}\n"
            f"  Telefon: {self.phone}\n"
            f"  WWW: {self.website_url}"
        )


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
