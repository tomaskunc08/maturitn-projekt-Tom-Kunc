import sqlite3

import pygame

import databaze
from nastaveni import SEDA, BILA, CERNA, POCET_POLICEK, VYSKA_LISTY, VELIKOSTI_POLICKA
from okno import Tlacitko


def uvod(okno):
    """První okno - přihlášení nebo host."""
    while True:
        volba = okno.vyber_tlacitko("HAD", ["Přihlásit se", "Host"])
        if volba == "Host":
            return
        if prihlaseni(okno):
            return


def prihlaseni(okno):
    """Okno s přihlášením. Vrátí True po přihlášení, False po kliknutí na Zpět."""
    stred = okno.sirka // 2
    texty = ["", ""]  # 0 = jméno, 1 = heslo
    delky = [15, 30]  # nejvyšší počet znaků
    pole = [pygame.Rect(stred - 190, 160, 380, 45),
            pygame.Rect(stred - 190, 250, 380, 45)]
    aktivni = 0  # do kterého pole se píše
    zprava = ""
    prihlasit = Tlacitko("Přihlásit se", stred, 390)
    zpet = Tlacitko("Zpět", stred, 470)

    while True:
        odeslat = False
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                okno.konec()
            if zpet.kliknuto(udalost):
                return False
            if prihlasit.kliknuto(udalost):
                odeslat = True

            # kliknutí do pole
            if udalost.type == pygame.MOUSEBUTTONDOWN:
                for i in range(2):
                    if pole[i].collidepoint(udalost.pos):
                        aktivni = i

            # psaní textu
            if udalost.type == pygame.TEXTINPUT:
                texty[aktivni] = (texty[aktivni] + udalost.text)[:delky[aktivni]]
            if udalost.type == pygame.KEYDOWN:
                if udalost.key == pygame.K_BACKSPACE:
                    texty[aktivni] = texty[aktivni][:-1]
                elif udalost.key == pygame.K_TAB:
                    aktivni = 1 - aktivni
                elif udalost.key == pygame.K_RETURN:
                    odeslat = True

        # ověření v databázi
        if odeslat:
            try:
                okno.id_hrace = databaze.prihlas(texty[0], texty[1])
                if okno.id_hrace is not None:
                    return True
                zprava = "Špatné jméno nebo heslo."
            except (sqlite3.Error, OSError):
                zprava = "Nejde se připojit k databázi."

        # vykreslení
        okno.plocha.fill(SEDA)
        okno.napis("Přihlášení", stred, 70, velky=True)
        okno.napis("Username", stred, 140)
        okno.napis("Heslo", stred, 230)
        for i in range(2):
            pygame.draw.rect(okno.plocha, BILA, pole[i])
            if i == aktivni:
                pygame.draw.rect(okno.plocha, CERNA, pole[i], 2)
        okno.napis(texty[0], stred, pole[0].centery)
        okno.napis("*" * len(texty[1]), stred, pole[1].centery)
        okno.napis(zprava, stred, 325)
        prihlasit.nakresli(okno)
        zpet.nakresli(okno)
        okno.napis("Nemáš účet?", stred, 540)
        okno.napis("Zaregistruj se na stránce hry.", stred, 570)
        pygame.display.flip()
        okno.hodiny.tick(30)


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
