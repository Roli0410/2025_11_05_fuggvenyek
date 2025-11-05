"""Írj eljárást, amely paraméterül kapott 2 számot összehasonlít, és a képernyőre kiírja, melyik a nagyobb szám!
Kezeld azt az esetet is, ha a két szám egyenlő!
"""

def szamok_osszehasonlitasa(szam1, szam2 ):
    if szam1 > szam2:
        print(f"A(z) {szam1} nagyobb mint a(z) {szam2}")
    elif szam1 < szam2:
        print(f"A(z) {szam2} nagyobb mint a(z) {szam1}")
    else:
        print("A két szám egyenlő")

szam1 = int(input("Adj meg egy számot. "))
szam2 = int(input("Adj meg egy számot. "))
szamok_osszehasonlitasa(szam1, szam2)
