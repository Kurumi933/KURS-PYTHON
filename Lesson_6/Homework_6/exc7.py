# Stwórz funkcję analiza_listy(lista: list[int]) , która
# przyjmuje listę liczb i zwraca krotkę zawierającą trzy wartości: minimum, maksimum i sumę
# elementów z listy

def list_analyze(lists: list[int]):
    minimum = min(lists)
    maximum = max(lists)
    total = sum(lists)
    return(minimum, maximum, total)
print(list_analyze([3, 5, 9]))

