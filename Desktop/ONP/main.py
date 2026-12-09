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
            
            tokeny.append((liczba)) 
        elif znak in "+-*/()":
            tokeny.append(znak)
            i += 1

        else:
            raise ValueError(f"Niepoprawny znak: {znak}")

    return tokeny


def zamienNaONP(tokeny):
    onp = []
    stos = []
    priorytet = {
        "+": 1,
        "-": 1,
        "*": 2,
        "/": 2,
        "neg": 3
    }
    i = 0 # numer pozycji znaku w tokenach
    oczekujeLiczby = True

    while i < len(tokeny):
        token = tokeny[i]

        if token not in ["+", "-", "*", "/", "(", ")"]:
            if not oczekujeLiczby:
                raise ValueError("Brakuje operatora!")  
            onp.append(token)
            oczekujeLiczby = False
            
        elif token == "(":
            if not oczekujeLiczby:
                raise ValueError("Brakuje operatora przed nawiasem!")
            stos.append(token)

        elif token == ")":
            if oczekujeLiczby:
                raise ValueError("Niepoprawne wyrażenie!")
            while stos and stos[-1] != "(":
                onp.append(stos.pop())

            if not stos:
                raise ValueError("Nieprawidłowe nawiasy!")

            stos.pop()

            if stos and stos[-1] == "neg":
                onp.append(stos.pop())

            oczekujeLiczby = False

        elif token in "+-*/":
            if not oczekujeLiczby:
                while (
                    stos
                    and stos[-1] != "("
                    and priorytet[stos[-1]] >= priorytet[token]
                ):
                    onp.append(stos.pop())
                stos.append(token)
                oczekujeLiczby = True
            else:
                raise ValueError("Niepoprawne użycie operatora!")
        i += 1
    if oczekujeLiczby:
        raise ValueError("Niepoprawne wyrażenie!")
    while stos:
        if stos[-1] == "(":
            raise ValueError("Nieprawidłowe nawiasy!")
        onp.append(stos.pop())
    return onp

def obliczONP(onp):
    stos = []
    for token in onp:
        #
    return stos[0]

wyrazenie = input("Podaj wyrażenie: ")
try:
    tokeny = podzielWyrazenie(wyrazenie)
    onp = zamienNaONP(tokeny)
    print("Tokeny:", tokeny)
    print("ONP:", " ".join(onp))
except ValueError as blad:
    print("BŁĄD:", blad)