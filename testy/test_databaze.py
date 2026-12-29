# Automatizované testy databáze
import os
import sys
import tempfile
import unittest

# aby test našel soubory ve složce hra
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hra"))

import databaze


class TestDatabaze(unittest.TestCase):
    """Testy přihlášení a ukládání výsledku."""

    def setUp(self):
        """Před každým testem připraví novou databázi, aby se nezměnila ta opravdová."""
        self.slozka = tempfile.TemporaryDirectory()
        databaze.SOUBOR = os.path.join(self.slozka.name, "test.db")

    def tearDown(self):
        """Po každém testu zkušební databázi smaže."""
        self.slozka.cleanup()

    def test_prihlaseni(self):
        """Správné heslo vrátí id hráče, špatné vrátí None."""
        self.assertEqual(databaze.prihlas("adam", "heslo123"), 1)
        self.assertIsNone(databaze.prihlas("adam", "spatne"))

    def test_ulozeni_vysledku(self):
        """Hra se 60 body se uloží a hráč dostane odznak Začátečník."""
        databaze.uloz_vysledek(1, 60, 20)
        mydb = databaze.pripoj()
        hra = mydb.execute("SELECT skore, delka_hry FROM hry WHERE id_hrace = 1 ORDER BY id_hry DESC").fetchone()
        odznaky = mydb.execute("SELECT id_odznaku FROM hraci_odznaky WHERE id_hrace = 1 ORDER BY id_odznaku").fetchall()
        mydb.close()
        self.assertEqual(hra, (60, 20))
        self.assertEqual(odznaky, [(1,), (2,)])


if __name__ == "__main__":
    unittest.main()
