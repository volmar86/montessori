# ============================================================
#  RECHNER — Text-Version, Lösung
# ============================================================

def schoen(zahl):
    zahl = round(zahl, 8)
    if zahl == int(zahl):
        return str(int(zahl))
    return str(zahl)


ergebnis = 0

while True:
    eingabe = input("Erste Zahl (ans = letztes Ergebnis, q = Ende): ")
    if eingabe == "q":
        break
    if eingabe == "ans":
        zahl1 = ergebnis
    else:
        zahl1 = float(eingabe)

    zeichen = input("Rechenzeichen (+ - * /): ")
    zahl2 = float(input("Zweite Zahl: "))

    if zeichen == "+":
        ergebnis = zahl1 + zahl2
    elif zeichen == "-":
        ergebnis = zahl1 - zahl2
    elif zeichen == "*":
        ergebnis = zahl1 * zahl2
    elif zeichen == "/":
        if zahl2 == 0:
            print("Durch 0 geht nicht!")
            continue
        ergebnis = zahl1 / zahl2
    else:
        print("Das Zeichen kenne ich nicht.")
        continue

    print("Ergebnis:", schoen(ergebnis))

print("Tschüss!")
