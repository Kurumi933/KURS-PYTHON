# Napisz funkcję wielokrotne_powitanie(imie: str, ilosc:
# int) -> None , która wyświetla powitanie f"Cześć, {imie}!" tyle razy, ile wynosi
# ilosc . Ta funkcja nie powinna niczego zwracać.

# def wielokrotne_powitanie(imie: str, ilosc: int = 1)-> None:
#     return f"Cześć, {imie}!" * {ilosc}
def powitanie(imie: str, ilosc: int = 7) -> None:
    print((f"Cześć, {imie}! ") * ilosc)
    