# Okno před hrou - nastavení
from nastaveni import POCET_POLICEK, VYSKA_LISTY, VELIKOSTI_POLICKA


def vyber_nastaveni(okno):
    """Výběr ovládání a potom výběr rozlišení."""
    okno.ovladani = okno.vyber_tlacitko("Ovládání", ["Šipky", "WSAD", "Oboje"])

    # text tlačítka -> velikost políčka
    rozliseni = {}
    for policko in VELIKOSTI_POLICKA:
        sirka = policko * POCET_POLICEK
        rozliseni["{} x {}".format(sirka, sirka + VYSKA_LISTY)] = policko
    volba = okno.vyber_tlacitko("Rozlišení", list(rozliseni))
    okno.nastav_rozliseni(rozliseni[volba])
