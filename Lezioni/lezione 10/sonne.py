# ============================================================
#  DIE SONNE — ein Kreis in der Mitte, Strahlen rundherum
#
#  Du baust die Sonne in 4 Schritten. Die Zahlen oben kannst
#  du später ändern: dann wird die Sonne anders!
#
#  Schritt 1: Gehe zum Startpunkt unten am Kreis.
#  Schritt 2: Zeichne den gelben Kreis.
#  Schritt 3: Gehe zurück in die Mitte.
#  Schritt 4: Zeichne die Strahlen mit einer Schleife.
# ============================================================

from turtle import *

# ====== EINSTELLUNGEN – hier darfst du Zahlen ändern ======
radius = 60          # so groß ist der Kreis
strahlen = 12        # so viele Strahlen hat die Sonne
laenge = 40          # so lang ist jeder Strahl
abstand = 15         # so viel Platz zwischen Kreis und Strahl
# ==========================================================

winkel = 360 / strahlen      # so weit drehst du dich nach jedem Strahl

setup(500, 500)
bgcolor("lightskyblue")
speed(0)
hideturtle()

# ---------- Schritt 1: zum Startpunkt ----------
# Der Kreis beginnt immer UNTEN. Der Startpunkt ist also
# (0, -radius), und die Schildkröte schaut nach rechts (0 Grad).
# hier kommt dein Code


# ---------- Schritt 2: der Kreis ----------
# Tipp: color("orange", "yellow") und begin_fill() / end_fill()
# hier kommt dein Code


# ---------- Schritt 3: zurück in die Mitte ----------
# hier kommt dein Code


# ---------- Schritt 4: die Strahlen ----------
# EIN Strahl: Stift hoch, vorwärts bis zum Strahl-Anfang, Stift runter,
# Strahl zeichnen, Stift hoch, zurück in die Mitte, ein Stück drehen.
# Das machst du  strahlen  Mal  -> for i in range(strahlen):
# hier kommt dein Code


done()
