class Employee:
    def __init__(
        self,
        first_name,
        last_name,
        hire_date,
        birh_date,
        city,
        street,
        zip_code,
        phone,
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.hire_date = hire_date
        self.bith_date = birh_date
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.phone = phone

    def __str__(self):
        return (
            f"Pracownik: {self.first_name} {self.last_name}\n"
            f"Data zatrudnienia: {self.hire_date}\n"
            f"Data urodzenia: {self.bith_date}\n"
            f"Dane zamieszkania: {self.city}, "
            f"ul. {self.street}, {self.zip_code}\n"
            f"Telefon: {self.phone} \n"
        )
