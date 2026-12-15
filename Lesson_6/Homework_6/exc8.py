# Napisz funkcję stworz_profil(imie, **dane_dodatkowe) , która
# przyjmuje imię oraz dowolną liczbę nazwanych argumentów (np. wiek=30 ,
# miasto="Warszawa" ). Funkcja powinna zwrócić słownik z profilem użytkownika, gdzie
# klucz 'imie' jest obowiązkowy, a reszta danych jest pobierana z **dane_dodatkowe.

def stworz_profil(name, **information):
    return {'name': name, **information}

print(stworz_profil('Mateusz', age=30, city="Warsaw"))