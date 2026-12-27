# Samotná hra - ovládání, vykreslování a herní smyčka
import pygame

from had import Had
from nastaveni import (SVETLE_SEDA, POZADI_1, POZADI_2,
                       POCET_POLICEK, VYSKA_LISTY, RYCHLOST, UHLY, UHLY_ZATACKY)


def ovladej(okno, had, klavesa):
    """Změní směr hada podle klávesy a vybraného ovládání."""
    if okno.ovladani in ["Šipky", "Oboje"]:
        if klavesa == pygame.K_UP:
            had.zmen_smer(0, -1)
        elif klavesa == pygame.K_DOWN:
            had.zmen_smer(0, 1)
        elif klavesa == pygame.K_LEFT:
            had.zmen_smer(-1, 0)
        elif klavesa == pygame.K_RIGHT:
            had.zmen_smer(1, 0)

    if okno.ovladani in ["WSAD", "Oboje"]:
        if klavesa == pygame.K_w:
            had.zmen_smer(0, -1)
        elif klavesa == pygame.K_s:
            had.zmen_smer(0, 1)
        elif klavesa == pygame.K_a:
            had.zmen_smer(-1, 0)
        elif klavesa == pygame.K_d:
            had.zmen_smer(1, 0)


def smer_mezi(odkud, kam):
    """Vrátí směr z jednoho políčka na sousední."""
    return (kam[0] - odkud[0], kam[1] - odkud[1])


def vyber_obrazek(okno, had, i):
    """Vrátí otočený obrázek pro políčko hada s pořadím i (0 je hlava)."""
    if i == 0:
        return pygame.transform.rotate(okno.hlava, UHLY[had.posledni_smer])

    k_hlave = smer_mezi(had.telo[i], had.telo[i - 1])
    # poslední políčko je ocas
    if i == len(had.telo) - 1:
        return pygame.transform.rotate(okno.ocas, UHLY[k_hlave])

    # rovné tělo má sousedy naproti sobě
    k_ocasu = smer_mezi(had.telo[i], had.telo[i + 1])
    if k_hlave == (-k_ocasu[0], -k_ocasu[1]):
        return pygame.transform.rotate(okno.telo, UHLY[k_hlave])

    # zatáčka, dvojice stran může být i v opačném pořadí
    strany = (k_hlave, k_ocasu)
    if strany not in UHLY_ZATACKY:
        strany = (k_ocasu, k_hlave)
    return pygame.transform.rotate(okno.zatacka, UHLY_ZATACKY[strany])


def nakresli_policko(okno, pozice, obrazek):
    """Nakreslí obrázek na jedno políčko (kus hada nebo jablko)."""
    x = pozice[0] * okno.policko
    y = pozice[1] * okno.policko + VYSKA_LISTY
    okno.plocha.blit(obrazek, (x, y))


def nakresli_pozadi(okno):
    """Nakreslí kostkované pozadí ze dvou odstínů zelené."""
    for x in range(POCET_POLICEK):
        for y in range(POCET_POLICEK):
            barva = POZADI_1 if (x + y) % 2 == 0 else POZADI_2
            pygame.draw.rect(okno.plocha, barva, (x * okno.policko, y * okno.policko + VYSKA_LISTY,
                                                 okno.policko, okno.policko))


def nakresli_hru(okno, had, cas):
    """Nakreslí pozadí, lištu, jablko a hada."""
    nakresli_pozadi(okno)
    pygame.draw.rect(okno.plocha, SVETLE_SEDA, (0, 0, okno.sirka, VYSKA_LISTY))
    okno.napis("Skóre: {}".format(had.skore), 100, VYSKA_LISTY // 2)
    okno.napis("Čas: {} s".format(cas), okno.sirka - 100, VYSKA_LISTY // 2)

    nakresli_policko(okno, had.jablko, okno.jablko)
    for i in range(len(had.telo)):
        nakresli_policko(okno, had.telo[i], vyber_obrazek(okno, had, i))
    pygame.display.flip()


def hraj(okno):
    """Jedna hra - herní smyčka. Vrátí tlačítko, na které hráč klikl po konci."""
    had = Had()
    cas = 0
    start = pygame.time.get_ticks()

    while had.zije and not had.vyhra:
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                okno.konec()
            if udalost.type == pygame.KEYDOWN:
                ovladej(okno, had, udalost.key)

        had.posun()
        cas = (pygame.time.get_ticks() - start) // 1000
        nakresli_hru(okno, had, cas)
        okno.hodiny.tick(RYCHLOST)

    popis = "Skóre: {}".format(had.skore)
    nadpis = "VÝHRA" if had.vyhra else "GAME OVER"
    return okno.vyber_tlacitko(nadpis, ["Play again", "Menu", "Quit"], popis)
