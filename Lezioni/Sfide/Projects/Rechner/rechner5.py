# ============================================================
#  RECHNER 5 — die Kasse
#
#  Der Rechner fragt fünf Preise und zählt alles zusammen.
#  Preise mit Komma schreibt man mit Punkt: 1.50
# ============================================================

summe = 0

for i in range(5):
    preis = float(input("Preis: "))
    summe = summe + preis

print("Zusammen:", round(summe, 2))

# Aufgabe 1: Gib fünf Preise ein, zum Beispiel 1.50, 2.20, 0.99,
#            3, 4.10. Rechne im Kopf nach.
# Aufgabe 2: Mach daraus zehn Preise.
# Aufgabe 3: Wie wäre es mit  print("Zusammen:", summe)  ohne
#            round? Probier verschiedene Preise.
# Herausforderung: Der Rechner soll auch sagen, wie viel
#            Durchschnitt ein Artikel kostet.
