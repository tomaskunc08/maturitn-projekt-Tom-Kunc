# Nastavení hry - barvy, obrázky, velikosti a rychlost

# Barvy (červená, zelená, modrá)
SEDA = (150, 150, 150)
SVETLE_SEDA = (200, 200, 200)
BILA = (255, 255, 255)
CERNA = (0, 0, 0)
ZELENA = (0, 150, 0)
TMAVE_ZELENA = (0, 90, 0)
CERVENA = (200, 0, 0)

# Dva odstíny zelené pro kostkované pozadí
POZADI_1 = (170, 215, 80)
POZADI_2 = (150, 200, 65)

# Směry (x, y), y roste směrem dolů
NAHORU = (0, -1)
DOLU = (0, 1)
VLEVO = (-1, 0)
VPRAVO = (1, 0)

# O kolik stupňů se otočí obrázek hlavy, těla a ocasu (nakreslené jsou doprava)
UHLY = {VPRAVO: 0, NAHORU: 90, VLEVO: 180, DOLU: 270}

# O kolik stupňů se otočí zatáčka podle toho, které dvě strany spojuje
UHLY_ZATACKY = {
    (VLEVO, DOLU): 0,
    (DOLU, VPRAVO): 90,
    (VPRAVO, NAHORU): 180,
    (NAHORU, VLEVO): 270
}

# Herní plocha má 30 x 30 políček, nahoře je lišta se skóre a časem
POCET_POLICEK = 30
VYSKA_LISTY = 40

# Velikosti políčka pro 3 rozlišení (600x640, 750x790, 900x940)
VELIKOSTI_POLICKA = [20, 25, 30]

# Kolikrát za sekundu se had pohne
RYCHLOST = 10

# Kolik bodů je za jedno jablko
BODY_ZA_JABLKO = 10
