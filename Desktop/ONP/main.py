def podzielWyrazenie(wyrazenie):
    tokeny = []

    i = 0
    if not wyrazenie.strip():
        raise ValueError("Wyrażenie nie może być puste!")
    while i < len(wyrazenie):
        znak = wyrazenie[i]

        if znak.isspace():
            i += 1

        elif znak in "0123456789":
            liczba = ""
            while i < len(wyrazenie) and (wyrazenie[i] in "0123456789" or wyrazenie[i] == "."):
                liczba += wyrazenie[i]
                i += 1

            if liczba == "." or liczba.count(".") > 1:
                raise ValueError("Niepoprawna liczba!")
            
            tokeny.append(float(liczba)) 
        elif znak in "+-*/()":
            tokeny.append(znak)
            i += 1

        else:
            raise ValueError(f"Niepoprawny znak: {znak}")

    return tokeny

wyrazenie = input("Podaj wyrażenie: ")
try:
    tokeny = podzielWyrazenie(wyrazenie)
    print(tokeny)
except ValueError as blad:
    print("BŁĄD:", blad)