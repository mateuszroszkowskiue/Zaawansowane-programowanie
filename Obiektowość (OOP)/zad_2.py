from classes.book import Book
from classes.employee import Employee
from classes.library import Library
from classes.order import Order
from classes.student import Student

lib1 = Library(
    "Katowice", "Miła 1", "48-492", "Pon-Pt: 08:00 - 20:00", "123456789"
)
lib2 = Library(
    "Warszawa", "Mazowiecka 2", "01-120", "Pon-Sob: 09:00 - 18:00", "987654321"
)

book1 = Book("Wiedźmin", lib1, "1993", "Andrzej", "Sapkowski", 320)
book2 = Book("Lalka", lib1, "1890", "Bolesław", "Prus", 500)
book3 = Book("Pan Tadeusz", lib2, "1834", "Adam", "Mickiewicz", 350)
book4 = Book("Hobbit", lib2, "1937", "J.R.R.", "Tolkien", 310)
book5 = Book("Solaris", lib1, "1961", "Stanisław", "Lem", 220)

emp1 = Employee(
    "Jan",
    "Kowalski",
    "2020-01-15",
    "1990-05-12",
    "Warszawa",
    "Polna 10",
    "00-625",
    "555111222",
)
emp2 = Employee(
    "Anna",
    "Nowak",
    "2021-06-01",
    "1992-08-20",
    "Kraków",
    "Długa 5",
    "31-147",
    "555333444",
)
emp3 = Employee(
    "Piotr",
    "Zieliński",
    "2022-03-10",
    "1988-11-05",
    "Warszawa",
    "Szeroka 3",
    "00-712",
    "555666777",
)

stud1 = Student("Katarzyna Wiśniewska", [70, 80, 90])
stud2 = Student("Michał Wójcik", [40, 45, 50])
stud3 = Student("Magdalena Kamińska", [85, 90, 95])

order1 = Order(emp1, stud1, [book1, book2], "2026-10-24")
order2 = Order(emp2, stud2, [book3, book4, book5], "2026-10-30")

print(order1)
print("\n")
print(order2)
