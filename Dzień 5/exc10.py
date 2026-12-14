# Zdefiniuj kursy w słowniku, np. kursy = {"USD": 4.0, "EUR": 4.3} .
# W pętli while True zapytaj użytkownika o kwotę w PLN i walutę (USD/EUR).
# Użyj if-elif-else , aby sprawdzić wybraną walutę i obliczyć wynik.
# Sformatuj wynik do dwóch miejsc po przecinku, używając f-stringa.
# Zapytaj użytkownika, czy chce kontynuować. Jeśli odpowie "nie", użyj break 

rates = {"USD": 4.0, "EUR": 4.3}

while True:
    amount = float(input("Enter amount in PLN:"))
    currency = input("Enter curency in (USD/EUR):")

    if currency == "USD":
        result = amount / rates["USD"]
        print(f"{amount:.2f} PLN = {result:.2f} USD")
    elif currency == "EUR":
        result = amount / rates["EUR"]
        print(f"{amount:.2f} PLN = {result:.2f} EUR")
    else:
        print("Unknown currency, choose USD/EUR.")

    next = input("You wanna continue ? (yes/no):")
    if next == "no":
        break




