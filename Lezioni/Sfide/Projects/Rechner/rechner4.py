# ============================================================
#  RECHNER 4 — der Rechner fragt dreimal
#
#  Alles, was eingerückt ist, wird wiederholt.
# ============================================================

for runde in range(3):
    print("Rechnung Nummer", runde + 1)
    zahl1 = int(input("Erste Zahl: "))
    zahl2 = int(input("Zweite Zahl: "))
    print(zahl1, "+", zahl2, "=", zahl1 + zahl2)
    print(zahl1, "*", zahl2, "=", zahl1 * zahl2)
    print()

print("Fertig!")

# Aufgabe 1: Wie oft läuft die Schleife? Drücke Run und zähle.
# Aufgabe 2: Mach daraus fünf Rechnungen.
# Aufgabe 3: Warum steht da  runde + 1 ?  Lösche das  + 1  und
#            schau, was passiert.
# Aufgabe 4: Die Zeile  print("Fertig!")  ist nicht eingerückt.
#            Rücke sie ein (Tab-Taste). Was ist anders?
