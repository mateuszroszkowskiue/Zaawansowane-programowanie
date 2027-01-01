from classes.property import Property


class Flat(Property):
    def __init__(self, area, rooms, price, adress, floor):
        super().__init__(area, rooms, price, adress)
        self.floor = floor

    def __str__(self):
        return (
            f"Mieszkanie: \n"
            f"Powierzchnia: {self.area} m^2 \n"
            f"Liczba pokoi: {self.rooms} \n"
            f"Cena: {self.price} PLN \n"
            f"Adres: {self.address} \n"
            f"Piętro: {self.floor}"
        )
