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

anzeige = ""


def taste(zeichen):
    global anzeige
    anzeige = anzeige + zeichen
    zeige(anzeige)


# Aufgabe 1: Drücke Run und klicke 1, 2, 3 und dann +.
#            Was steht auf dem Bildschirm? Warum?
#
# Aufgabe 2: Die Zeile  anzeige = anzeige + zeichen  ist wie
#            "hänge das neue Zeichen hinten dran".
#            Probiere: statt  + zeichen  schreibe  + zeichen + zeichen
#            Was passiert jetzt bei jedem Klick?
#
# Aufgabe 3: Ändere die allererste Zeile in  anzeige = "Hallo "
#            Drücke Run und klicke ein paar Tasten. Was siehst du?
#            (Mach es danach wieder rückgängig.)
#
# Aufgabe 4: Du hast jetzt eine Tastatur. Das ist der erste Teil
#            eines Rechners: die Zahlen eingeben.


# ==========================================================
#  ENDE VON DEINEM CODE — darunter nichts ändern
# ==========================================================

onscreenclick(klick)
zeige(anzeige)
done()
