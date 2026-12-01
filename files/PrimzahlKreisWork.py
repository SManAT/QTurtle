import math

from qturtle_app.svg_turtle_class import SVGTurtle

# Turtle erstellen und konfigurieren
t = SVGTurtle(width=400, height=400, filename="Primzahlkreis.svg")
t.color("green")
t.speed(8)





t.save_svg()
