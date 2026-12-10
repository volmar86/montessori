# ============================================================
#  GRAFISCHER RECHNER
#
#  Den oberen Teil (MOTOR) hat Python schon gebaut:
#  Tasten zeichnen, Klicks erkennen, Anzeige schreiben.
#  Du schreibst nur den Teil zwischen den dicken Linien.
#
#  Zwei Dinge, die du von dort aus benutzen kannst:
#     zeige("123")      schreibt "123" auf den Bildschirm
#     taste(zeichen)    wird bei jedem Klick aufgerufen, mit
#                       dem Zeichen der Taste: "7", "+", "C" ...
# ============================================================

from turtle import *

# ---------- MOTOR: nicht ändern ----------------------------

zelle = 70          # Grösse einer Taste
links = -140        # linker Rand der Tasten
oben = 120          # oberer Rand der Tasten

tasten = [
    ["C",  "+/-", "%", "/"],
    ["7",  "8",   "9", "*"],
    ["4",  "5",   "6", "-"],
    ["1",  "2",   "3", "+"],
    ["0",  "0",   ".", "="],     # zwei gleiche nebeneinander = eine breite Taste
]

setup(340, 520)
title("Rechner")
bgcolor("#1c1c1c")
tracer(0)

stift = Turtle()
stift.hideturtle()
stift.speed(0)
stift.penup()

anzeiger = Turtle()
anzeiger.hideturtle()
anzeiger.penup()


def farbe_der_taste(zeichen):
    if zeichen in ["+", "-", "*", "/", "="]:
        return "#ff9500", "white"
    if zeichen in ["C", "+/-", "%"]:
        return "#a5a5a5", "black"
    return "#3a3a3a", "white"


def taste_malen(spalte, reihe, breite):
    zeichen = tasten[reihe][spalte]
    flaeche, schrift = farbe_der_taste(zeichen)
    x = links + spalte * zelle + 3
    y = oben - reihe * zelle - 3
    b = breite * zelle - 6
    h = zelle - 6
    stift.goto(x, y)
    stift.fillcolor(flaeche)
    stift.begin_fill()
    stift.goto(x + b, y)
    stift.goto(x + b, y - h)
    stift.goto(x, y - h)
    stift.goto(x, y)
    stift.end_fill()
    stift.goto(x + b / 2, y - h / 2 - 12)
    stift.pencolor(schrift)
    stift.write(zeichen, align="center", font=("Arial", 22, "bold"))


for reihe in range(5):
    spalte = 0
    while spalte < 4:
        breite = 1
        if spalte < 3 and tasten[reihe][spalte] == tasten[reihe][spalte + 1]:
            breite = 2
        taste_malen(spalte, reihe, breite)
        spalte = spalte + breite


def zeige(text):
    anzeiger.clear()
    anzeiger.goto(125, 165)
    anzeiger.pencolor("white")
    if len(text) <= 9:
        anzeiger.write(text, align="right", font=("Courier", 34, "bold"))
    else:
        anzeiger.write(text, align="right", font=("Courier", 20, "bold"))
    update()


def klick(x, y):
    spalte = int((x - links) // zelle)
    reihe = int((oben - y) // zelle)
    if 0 <= spalte < 4 and 0 <= reihe < 5:
        taste(tasten[reihe][spalte])


# ==========================================================
#  DEIN CODE — ab hier schreibst du
# ==========================================================

anzeige = "0"


def taste(zeichen):
    zeige(zeichen)


# Aufgabe 1: Drücke Run und klicke auf die Tasten.
#            Was zeigt der Rechner an?
#
# Aufgabe 2: Die Ziffern sollen sich aneinanderhängen:
#            Klick 1, Klick 2, Klick 3 → 123.
#            Tipps:  global anzeige  als erste Zeile in taste()
#                    zeichen.isdigit()  ist True bei "0" bis "9"
#                    anzeige = anzeige + zeichen
#            Problem: am Anfang steht "0" da, und du bekommst "0123".
#            Wie löst du das?
#
# Aufgabe 3: Ein Rechenzeichen (+ - * /) wird gedrückt.
#            Merke dir die Zahl auf dem Bildschirm in zahl1 (float())
#            und das Zeichen in rechenzeichen. Die nächste Ziffer
#            soll wieder bei Null anfangen. Dafür brauchst du eine
#            Variable, zum Beispiel  neue_zahl = True.
#
# Aufgabe 4: Die Taste "=" rechnet. zahl1, rechenzeichen und die
#            Zahl auf dem Bildschirm → if / elif → Ergebnis anzeigen.
#
# Aufgabe 5: "C" löscht alles. "." nur einmal pro Zahl.
#            Durch 0 teilen: "Fehler" anzeigen.
#            7.0 soll 7 heissen.
#
# Aufgabe 6: 3 + 4 + 5 = 12 soll gehen (Kettenrechnung),
#            dann "%" und "+/-".


# ==========================================================
#  ENDE VON DEINEM CODE — darunter nichts ändern
# ==========================================================

onscreenclick(klick)
zeige(anzeige)
done()
