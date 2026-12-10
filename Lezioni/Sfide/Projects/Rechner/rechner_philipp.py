# ============================================================
#  RECHNER — Text-Version (für Philipp)
#
#  Das hier kann schon + . Mach daraus einen richtigen Rechner.
# ============================================================

zahl1 = float(input("Erste Zahl: "))
zeichen = input("Rechenzeichen (+ - * /): ")
zahl2 = float(input("Zweite Zahl: "))

if zeichen == "+":
    print("Ergebnis:", zahl1 + zahl2)

# Aufgabe 1: Baue  elif  für  -  *  und  /  dazu.
#
# Aufgabe 2: Was passiert bei einem falschen Zeichen, zum Beispiel "x"?
#            Schreibe ein  else:  mit einer Meldung.
#
# Aufgabe 3: Der Rechner soll nicht nach einer Rechnung enden.
#            Packe alles in eine  while True:  Schleife.
#            Wenn man als erste Eingabe "q" schreibt: break.
#            (Tipp: erst als Text einlesen, dann mit float() umwandeln.)
#
# Aufgabe 4: Teilen durch 0 stürzt ab. Fange es vorher ab:
#            wenn zahl2 == 0 → Meldung und  continue.
#
# Aufgabe 5: 7.0 sieht komisch aus. Zeige 7 an, wenn das Ergebnis
#            eine ganze Zahl ist.  Tipp:  ergebnis == int(ergebnis)
#
# Aufgabe 6 (schwer): Das Ergebnis soll als erste Zahl der nächsten
#            Rechnung weiterverwendet werden, wie bei "ans" am
#            Taschenrechner.
