# Automatizované testy pravidel hry
import os
import sys
import unittest

# aby test našel soubory ve složce hra
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hra"))

from had import Had
from nastaveni import POCET_POLICEK


class TestHad(unittest.TestCase):
    """Testy hada."""

    def test_naraz_do_zdi(self):
        """Had na pravém okraji po dalším kroku doprava narazí."""
        had = Had()
        had.telo = [(POCET_POLICEK - 1, 5), (POCET_POLICEK - 2, 5), (POCET_POLICEK - 3, 5)]
        had.posun()
        self.assertFalse(had.zije)

    def test_snezeni_jablka(self):
        """Po snědení jablka je had delší o 1 a má o 10 bodů víc."""
        had = Had()
        x, y = had.telo[0]
        had.jablko = (x + 1, y)
        had.posun()
        self.assertEqual(len(had.telo), 4)
        self.assertEqual(had.skore, 10)

    def test_naraz_do_sebe(self):
        """Had, který zatočí do svého těla, narazí."""
        had = Had()
        had.telo = [(5, 5), (4, 5), (4, 6), (5, 6), (6, 6)]
        had.zmen_smer(0, 1)
        had.posun()
        self.assertFalse(had.zije)


if __name__ == "__main__":
    unittest.main()
