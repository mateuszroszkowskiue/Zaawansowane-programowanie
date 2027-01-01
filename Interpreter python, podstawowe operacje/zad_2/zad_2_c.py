def print_parzyste(liczby):
    for liczba in liczby:
        if liczba % 2 == 0:
            print(liczba)


lista_liczb = list(range(1, 11))

print_parzyste(lista_liczb)
