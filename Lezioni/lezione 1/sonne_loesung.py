# ============================================================
#  DIE SONNE — Lösung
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
penup()
goto(0, -radius)

# ---------- Schritt 2: der Kreis ----------
color("orange", "yellow")
pensize(3)
pendown()
begin_fill()
circle(radius)
end_fill()
penup()

# ---------- Schritt 3: zurück in die Mitte ----------
goto(0, 0)

# ---------- Schritt 4: die Strahlen ----------
for i in range(strahlen):
    penup()
    forward(radius + abstand)
    pendown()
    forward(laenge)
    penup()
    backward(radius + abstand + laenge)
    left(winkel)

done()