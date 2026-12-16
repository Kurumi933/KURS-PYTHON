# Stwórz funkcję sprawdz_haslo(haslo: str) -> bool .
# Funkcja powinna sprawdzać, czy hasło spełnia następujące warunki i zwracać True lub
# False :
# Ma co najmniej 8 znaków.
# Zawiera co najmniej jedną wielką literę.
# Zawiera co najmniej jedną cyfrę. Napisz do niej pełną dokumentację (docstring i
# adnotacje).

def sprawdz_haslo(haslo: str) -> bool:
    return(
        len(haslo) >= 8
        and
        any(sign.isupper() for sign in haslo )
        and
        any(sign.isupper() for sign in haslo )
    )

print(sprawdz_haslo("Mateuszzz"))
print(sprawdz_haslo("mateusz123"))


    

    