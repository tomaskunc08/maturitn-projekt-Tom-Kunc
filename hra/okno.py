# Okno hry a tlačítka, používá je menu i samotná hra
import os
import sys

import pygame

from nastaveni import (SEDA, BILA, CERNA, ZELENA, TMAVE_ZELENA, CERVENA,
                       POCET_POLICEK, VYSKA_LISTY, VELIKOSTI_POLICKA)


class Tlacitko:
    """Bílé hranaté tlačítko s černým textem."""

    def __init__(self, text, x, y):
        """Vytvoří tlačítko, x a y je jeho střed."""
        self.text = text
        self.obdelnik = pygame.Rect(0, 0, 260, 60)
        self.obdelnik.center = (x, y)

    def nakresli(self, okno):
        """Nakreslí tlačítko do okna."""
        pygame.draw.rect(okno.plocha, BILA, self.obdelnik)
        okno.napis(self.text, self.obdelnik.centerx, self.obdelnik.centery)

    def kliknuto(self, udalost):
        """Vrátí True, když hráč klikl levým tlačítkem myši na tlačítko."""
        return (udalost.type == pygame.MOUSEBUTTONDOWN and udalost.button == 1
                and self.obdelnik.collidepoint(udalost.pos))


class Okno:
    """Okno hry - rozlišení, obrázky, psaní textu a okna s tlačítky."""

    def __init__(self):
        """Spustí pygame a nastaví výchozí hodnoty."""
        pygame.init()
        pygame.display.set_caption("Had")
        self.pismo = pygame.font.Font(None, 32)
        self.velke_pismo = pygame.font.Font(None, 64)
        self.hodiny = pygame.time.Clock()
        self.ovladani = "Šipky"
        self.nastav_rozliseni(VELIKOSTI_POLICKA[0])

    def nastav_rozliseni(self, policko):
        """Nastaví velikost políčka a podle ní velikost okna."""
        self.policko = policko
        self.sirka = policko * POCET_POLICEK
        self.vyska = self.sirka + VYSKA_LISTY
        self.plocha = pygame.display.set_mode((self.sirka, self.vyska))
        self.hlava = self.nacti_obrazek("hlava.png", self.ctverec(TMAVE_ZELENA))
        self.telo = self.nacti_obrazek("telo.png", self.ctverec(ZELENA))
        self.jablko = self.nacti_obrazek("jablko.png", self.ctverec(CERVENA))
        # když chybí ocas nebo zatáčka, použije se místo nich tělo
        self.ocas = self.nacti_obrazek("ocas.png", self.telo)
        self.zatacka = self.nacti_obrazek("zatacka.png", self.telo)

    def ctverec(self, barva):
        """Vrátí barevný čtverec velký jako jedno políčko."""
        obrazek = pygame.Surface((self.policko, self.policko))
        obrazek.fill(barva)
        return obrazek

    def nacti_obrazek(self, soubor, nahradni):
        """Načte obrázek ze složky obrazky. Když tam není, vrátí náhradní."""
        cesta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "obrazky", soubor)
        try:
            obrazek = pygame.image.load(cesta).convert_alpha()
            return pygame.transform.smoothscale(obrazek, (self.policko, self.policko))
        except (FileNotFoundError, pygame.error):
            return nahradni

    def napis(self, text, x, y, velky=False):
        """Napíše černý text, x a y je jeho střed."""
        pismo = self.velke_pismo if velky else self.pismo
        obrazek = pismo.render(text, True, CERNA)
        self.plocha.blit(obrazek, obrazek.get_rect(center=(x, y)))

    def konec(self):
        """Ukončí celý program."""
        pygame.quit()
        sys.exit()

    def vyber_tlacitko(self, nadpis, texty, popis=""):
        """Ukáže okno s tlačítky pod sebou a vrátí text toho, na které hráč klikl."""
        stred = self.sirka // 2
        tlacitka = []
        for i, text in enumerate(texty):
            tlacitka.append(Tlacitko(text, stred, 280 + i * 90))

        while True:
            for udalost in pygame.event.get():
                if udalost.type == pygame.QUIT:
                    self.konec()
                for tlacitko in tlacitka:
                    if tlacitko.kliknuto(udalost):
                        return tlacitko.text

            self.plocha.fill(SEDA)
            self.napis(nadpis, stred, 120, velky=True)
            self.napis(popis, stred, 190)
            for tlacitko in tlacitka:
                tlacitko.nakresli(self)
            pygame.display.flip()
            self.hodiny.tick(30)
