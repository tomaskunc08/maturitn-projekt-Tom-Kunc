# Práce s databází - přihlášení a uložení výsledku
import hashlib
import os
import sqlite3

# celá databáze je jeden soubor, stejný používá i web
SLOZKA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sql")
SOUBOR = os.path.join(SLOZKA, "had.db")


def vytvor_tabulky(mydb):
    """Vytvoří tabulky a vzorová data ze souborů ve složce sql."""
    skript = ""
    for nazev in ["schema.sql", "data.sql"]:
        with open(os.path.join(SLOZKA, nazev), encoding="utf-8") as soubor:
            skript += soubor.read()
    # BEGIN a COMMIT = provede se buď všechno, nebo nic
    mydb.executescript("BEGIN;" + skript + "COMMIT;")


def pripoj():
    """Připojí se k databázi a vrátí připojení."""
    mydb = sqlite3.connect(SOUBOR)
    # SQLite kontroluje cizí klíče, jen když se to zapne
    mydb.execute("PRAGMA foreign_keys = ON")

    # při prvním spuštění tabulky ještě neexistují
    tabulka = mydb.execute("SELECT name FROM sqlite_master WHERE name = 'hraci'").fetchone()
    if tabulka is None:
        vytvor_tabulky(mydb)
    return mydb


def prihlas(prezdivka, heslo):
    """Vrátí id hráče, nebo None když jméno nebo heslo nesedí."""
    prezdivka = prezdivka.strip()
    # v databázi není heslo, ale jen jeho hash
    heslo_hash = hashlib.sha256(heslo.encode()).hexdigest()

    mydb = pripoj()
    mycursor = mydb.cursor()
    mycursor.execute(
        "SELECT id_hrace FROM hraci WHERE prezdivka = ? AND heslo = ?",
        (prezdivka, heslo_hash)
    )
    radek = mycursor.fetchone()
    mycursor.close()
    mydb.close()

    if radek is None:
        return None
    return radek[0]


def uloz_vysledek(id_hrace, skore, delka_hry):
    """Uloží odehranou hru a přidá hráči odznaky."""
    # id odznaků: 1 = První hra, 2 = Začátečník, 3 = Pokročilý
    odznaky = [1]
    if skore >= 50:
        odznaky.append(2)
    if skore >= 100:
        odznaky.append(3)

    mydb = pripoj()
    mycursor = mydb.cursor()
    mycursor.execute(
        "INSERT INTO hry (id_hrace, skore, delka_hry) VALUES (?, ?, ?)",
        (id_hrace, skore, delka_hry)
    )
    # OR IGNORE = když už hráč odznak má, nic se nestane
    for id_odznaku in odznaky:
        mycursor.execute(
            "INSERT OR IGNORE INTO hraci_odznaky (id_hrace, id_odznaku) VALUES (?, ?)",
            (id_hrace, id_odznaku)
        )
    mydb.commit()
    mycursor.close()
    mydb.close()
