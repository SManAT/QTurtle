import math

from qturtle_app.svg_turtle_class import SVGTurtle

# Turtle erstellen und konfigurieren
t = SVGTurtle(width=400, height=400, filename="PrimzahlKreis.svg")
t.color("#14205a")
# t.speed(0)
t.lightspeed()


def getPunkt(b, n, p):
    """Punkt am Kreis gemäß Anleitung berechnen"""
    winkel = 2 * math.pi * x_pow_y_mod_n(b, n, p) / p
    x = radius * math.cos(winkel)
    y = radius * math.sin(winkel)
    return Punkt(x, y)


def rgb_to_hex(rgb):
    return "#{0:02x}{1:02x}{2:02x}".format(*rgb)


def bunteLinie(P1, P2):
    FARBEN = [
        (20, 30, 90),
        (30, 60, 130),
        (30, 95, 160),
        (20, 130, 170),
        (20, 160, 160),
        (60, 170, 130),
        (130, 170, 80),
        (200, 150, 40),
        (220, 110, 30),
        (200, 60, 40),
    ]
    vec = (P2 - P1) / 10

    Pm = P1
    # Linie in 10 verschiedenen Farben unterteilen
    for j in range(1, 11):

        P2 = P1 + j * vec
        t.pencolor(rgb_to_hex(FARBEN[j - 1]))
        t.teleport(Pm)
        t.goto(P2)
        Pm = P2


radius = 200
typen = [[19, 569], [115, 569], [240, 991], [51, 1009], [47, 1049], [60, 1427]]
typen = [[19, 569], [115, 569]]

t.circle([0, 0], radius)

for data in typen:
    b = data[0]
    p = data[1]

    t.setFilename(f"PrimzahlKreis{b}_{p}.svg")

    # Erste Punkt
    P1 = getPunkt(b, 1, p)
    for n in range(2, p - 1):
        # NachfolgePunkt berechnen
        P2 = getPunkt(b, n, p)
        # t.teleport(P1)
        # t.goto(P2)
        bunteLinie(P1, P2)

        # neuen Startpunkt setzen
        P1 = P2
    # letzter Punkt wieder zum Anfang
    t.teleport(P1)
    t.sleep(2)


t.save_svg()
