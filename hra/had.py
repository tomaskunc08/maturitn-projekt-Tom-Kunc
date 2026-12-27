# Pravidla hry - had, jablko a kolize (bez vykreslování)
import random

from nastaveni import POCET_POLICEK, BODY_ZA_JABLKO


class Had:
    """Had, jeho jablko a skóre."""

    def __init__(self):
        """Vytvoří hada dlouhého 3 políčka uprostřed plochy."""
        stred = POCET_POLICEK // 2
        # první políčko v seznamu je hlava
        self.telo = [(stred, stred), (stred - 1, stred), (stred - 2, stred)]
        self.smer = (1, 0)  # smer je (x, y), had začíná doprava
        self.posledni_smer = (1, 0)
        self.skore = 0
        self.zije = True
        self.vyhra = False
        self.nove_jablko()

    def nove_jablko(self):
        """Dá jablko na náhodné políčko, kde není had."""
        volna = []
        for x in range(POCET_POLICEK):
            for y in range(POCET_POLICEK):
                if (x, y) not in self.telo:
                    volna.append((x, y))

        # když není volné políčko, hráč vyhrál
        if len(volna) == 0:
            self.vyhra = True
        else:
            self.jablko = random.choice(volna)

    def zmen_smer(self, x, y):
        """Změní směr, had se ale nemůže otočit přímo dozadu."""
        if (x, y) != (-self.posledni_smer[0], -self.posledni_smer[1]):
            self.smer = (x, y)

    def posun(self):
        """Posune hada o jedno políčko a zkontroluje náraz a jablko."""
        x = self.telo[0][0] + self.smer[0]
        y = self.telo[0][1] + self.smer[1]
        self.posledni_smer = self.smer

        # náraz do zdi
        if x < 0 or x >= POCET_POLICEK or y < 0 or y >= POCET_POLICEK:
            self.zije = False
            return

        # náraz do sebe (poslední políčko se nepočítá, ocas se posune pryč)
        if (x, y) in self.telo[:-1]:
            self.zije = False
            return

        # přidáme novou hlavu, ocas ubereme jen když had nejedl
        self.telo.insert(0, (x, y))
        if (x, y) == self.jablko:
            self.skore += BODY_ZA_JABLKO
            self.nove_jablko()
        else:
            self.telo.pop()
