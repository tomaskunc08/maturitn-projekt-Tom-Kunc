
from hra import hraj
from menu import vyber_nastaveni
from okno import Okno


def main():
    """Celý průběh programu od nastavení po ukončení."""
    okno = Okno()
    vyber_nastaveni(okno)

    while True:
        volba = okno.vyber_tlacitko("HAD", ["Play", "Nastavení", "Quit"])
        if volba == "Nastavení":
            vyber_nastaveni(okno)
        if volba == "Play":
            volba = hraj(okno)
            while volba == "Play again":
                volba = hraj(okno)
        if volba == "Quit":
            okno.konec()


if __name__ == "__main__":
    main()
