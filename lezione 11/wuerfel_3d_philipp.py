# ============================================================
#  DER ECHTE 3D-WÜRFEL (für Philipp)
#
#  Dieser Würfel dreht sich wirklich im Raum. Jede Ecke hat drei
#  Zahlen (x, y, z). Bei jedem Bild werden die Ecken gedreht und
#  dann flach auf den Bildschirm gemalt.
# ============================================================

from turtle import *
from math import sin, cos, radians, sqrt
import time

# ====== EINSTELLUNGEN – hier darfst du Zahlen ändern ======
groesse = 100                # so groß ist der Würfel (Pixel pro Einheit)
grundfarbe = (255, 170, 0)   # Rot, Grün, Blau, jeweils 0 bis 255
neigung = 25                 # so viele Grad ist der Würfel nach vorn gekippt
schritt = 3                  # so viele Grad dreht er sich pro Bild
pause = 0.02                 # so lange wartet er zwischen zwei Bildern
runden = 3                   # so oft dreht er sich ganz herum
licht = (0.4, 0.7, 0.6)      # aus dieser Richtung kommt das Licht
# ==========================================================

setup(600, 600)
bgcolor("white")
tracer(0)
hideturtle()
pensize(2)
pencolor("black")

# Die 8 Ecken des Würfels
ecken = [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
         (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]

# Die 6 Flächen: welche 4 Ecken gehören dazu, und wohin zeigt die Fläche?
flaechen = [((4, 5, 6, 7), (0, 0, 1)),     # vorne
            ((0, 3, 2, 1), (0, 0, -1)),    # hinten
            ((1, 2, 6, 5), (1, 0, 0)),     # rechts
            ((0, 4, 7, 3), (-1, 0, 0)),    # links
            ((3, 7, 6, 2), (0, 1, 0)),     # oben
            ((0, 1, 5, 4), (0, -1, 0))]    # unten

# Das Licht auf Länge 1 bringen
laenge_licht = sqrt(licht[0] ** 2 + licht[1] ** 2 + licht[2] ** 2)
lx = licht[0] / laenge_licht
ly = licht[1] / laenge_licht
lz = licht[2] / laenge_licht


def drehen(punkt, winkel):
    x, y, z = punkt
    a = radians(winkel)
    b = radians(neigung)
    # um die senkrechte Achse drehen
    x1 = x * cos(a) + z * sin(a)
    z1 = -x * sin(a) + z * cos(a)
    # nach vorn kippen
    y2 = y * cos(b) - z1 * sin(b)
    z2 = y * sin(b) + z1 * cos(b)
    return x1, y2, z2


def zeichnen(winkel):
    clear()
    for nummern, normale in flaechen:
        nx, ny, nz = drehen(normale, winkel)
        if nz > 0:                      # nur Flächen, die zu uns zeigen
            hell = 0.35 + 0.65 * max(0, nx * lx + ny * ly + nz * lz)
            farbe = "#%02x%02x%02x" % (int(grundfarbe[0] * hell),
                                       int(grundfarbe[1] * hell),
                                       int(grundfarbe[2] * hell))
            punkte = [drehen(ecken[n], winkel) for n in nummern]
            fillcolor(farbe)
            penup()
            goto(punkte[0][0] * groesse, punkte[0][1] * groesse)
            pendown()
            begin_fill()
            for p in punkte[1:]:
                goto(p[0] * groesse, p[1] * groesse)
            goto(punkte[0][0] * groesse, punkte[0][1] * groesse)
            end_fill()
    update()


for runde in range(runden):
    for winkel in range(0, 360, schritt):
        zeichnen(winkel)
        time.sleep(pause)

done()

# ============================================================
#  AUFGABEN
#
#  1. Ändere grundfarbe und licht. Was passiert mit den Seiten?
#  2. Ändere  if nz > 0  in  if nz > -2.  Was siehst du? Warum
#     malen wir nur die Flächen, die zu uns zeigen?
#  3. Der Würfel dreht sich nur um eine Achse. Baue in  drehen()
#     eine zweite Drehung ein, so dass er auch taumelt.
#  4. Zwei Würfel nebeneinander mit verschiedenen Farben.
#     Was muss zeichnen() dafür als Zahlen bekommen?
# ============================================================
