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
            if oczekujeLiczby:
                if token == "-":
                    stos.append("neg")
                else:
                    raise ValueError("Niepoprawne użycie operatora!")
            else:
                while (
                    stos
                    and stos[-1] != "("
                    and priorytet[stos[-1]] >= priorytet[token]
                ):
                    onp.append(stos.pop())

                stos.append(token)
                oczekujeLiczby = True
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
        if token not in ["+", "-", "*", "/", "neg"]:
            stos.append(float(token))
        elif token == "neg":
            if len(stos) < 1:
                raise ValueError("Niepoprawne wyrażenie!")
            stos.append(-stos.pop())
        elif token in ["+", "-", "*", "/"]:
            if len(stos) < 2:
                raise ValueError("Niepoprawne wyrażenie!")
            b = stos.pop()
            a = stos.pop()
            if token == "+":
                wynik = a + b
            elif token == "-":
                wynik = a - b
            elif token == "*":
                wynik = a * b
            elif token == "/":
                if b == 0:
                    raise ValueError("Dzielenie przez zero!")
                wynik = a / b
            stos.append(wynik)
    if len(stos) != 1:
        raise ValueError("Niepoprawne wyrażenie!")
    return stos[0]

def main():
    wyrazenie = input("Podaj wyrażenie: ")
    try:
        tokeny = podzielWyrazenie(wyrazenie)
        onp = zamienNaONP(tokeny)
        wynik = obliczONP(onp)
        print("Tokeny:", tokeny)
        print("ONP:", " ".join(onp))
        print("Wynik:", wynik)
    except ValueError as blad:
        print("BŁĄD:", blad)

main()