# Stwórz listę imion: imiona = ["Anna", "Jan", "Piotr",
# "Kasia"] . Poproś użytkownika o podanie imienia do wyszukania. Użyj pętli for z
# instrukcją break oraz blokiem else , aby:
# Jeśli imię zostanie znalezione, wyświetlić "Znaleziono!" i przerwać pętlę.
# Jeśli pętla zakończy się bez znalezienia imienia, wyświetlić "Nie znaleziono imienia na
# liście."

names = ["Anna", "Jan", "Piotr", "Kasia"]

finds = input("Enter a name: ")
for name in names:
    if name == finds:
        print("Found a name")
        break
else:
    print("I can't find your name on list")
