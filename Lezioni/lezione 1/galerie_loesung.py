from turtle import *

setup(900, 600)
speed(0)
pensize(3)

# --- Runde 1 ---
color("red")
penup()
goto(-365, 200)
setheading(0)
pendown()
for i in range(4):
    forward(100)
    right(90)

# --- Runde 2 ---
color("navy")
penup()
goto(-155, 195)
setheading(0)
pendown()
for i in range(3):
    forward(100)
    right(120)

# --- Runde 3 ---
color("darkgreen")
penup()
goto(75, 200)
setheading(0)
pendown()
for i in range(6):
    forward(60)
    right(60)

# --- Runde 4 ---
color("orange")
penup()
goto(290, 210)
setheading(0)
pendown()
for i in range(8):
    forward(50)
    right(45)

# --- Runde 5 ---
color("purple")
penup()
goto(-375, -118)
setheading(0)
pendown()
for i in range(5):
    forward(120)
    right(144)

# --- Runde 6 ---
color("brown")
penup()
goto(-105, -72)
setheading(0)
pendown()
for i in range(36):
    forward(10)
    right(10)

# --- Runde 7 ---
color("darkcyan")
penup()
goto(105, -130)
setheading(0)
pendown()
for i in range(10):
    circle(30)
    right(36)

# --- Runde 8 ---
color("firebrick")
penup()
goto(290, -80)
setheading(0)
pendown()
for i in range(6):
    forward(60)
    dot(15)
    right(60)

# --- Runde 9 (Bonus) ---
color("magenta")
penup()
goto(-60, 70)
setheading(0)
pendown()
for i in range(12):
    forward(30)
    right(30)

hideturtle()
done()
