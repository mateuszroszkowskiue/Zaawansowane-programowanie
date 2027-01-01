from classes.property import Property


class House(Property):
    def __init__(self, area, rooms, price, adress, plot):
        super().__init__(area, rooms, price, adress)
        self.plot = plot

    def __str__(self):
        return (
            f"Dom: \n"
            f"Powierzchnia: {self.area} m^2 \n"
            f"Liczba pokoi: {self.rooms} \n"
            f"Cena: {self.price} PLN \n"
            f"Adres: {self.address} \n"
            f"Rozmiar działki: {self.plot} m^2"
        )
