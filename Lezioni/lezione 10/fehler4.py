# FEHLER 4 — Hier ist ein Fehler. Finde ihn und repariere ihn.
# Es soll ein Quadrat werden. Es kommt aber KEINE Fehlermeldung!

from turtle import *
speed(0)
penup()
goto(-200, 0)
pendown()

for i in range(4):
    forward(100)
right(90)

done()
