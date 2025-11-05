"""Írj eljárást, amely paraméterül kapott számról eldönti, és a képernyőre kiírja, hogy negatív, pozitív vagy nulla-e!"""


def szam_eldontese(number):
    if number > 0:
        print("potitív")
    elif number < 0:
        print("negatív")
    else:
        print("A szám nulla")

szam = int(input("Adj meg egy számot "))
szam_eldontese(szam)
