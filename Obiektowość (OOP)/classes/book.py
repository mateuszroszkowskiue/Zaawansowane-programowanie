class Book:
    def __init__(
        self,
        title,
        library,
        publication_date,
        author_name,
        author_surname,
        number_of_pages,
    ):
        self.title = title
        self.library = library
        self.publication_date = publication_date
        self.author_name = author_name
        self.author_surname = author_surname
        self.number_of_pages = number_of_pages

    def __str__(self):
        return (
            f'Książka "{self.title}" ({self.publication_date}) - '
            f"{self.author_name} {self.author_surname} - "
            f"Stron: {self.number_of_pages}\n"
            f"\tBiblioteka: {self.library}"
        )
