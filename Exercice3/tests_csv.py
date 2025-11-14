import os
import unittest
from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
)

class TestCsvReader(unittest.TestCase):
    def setUp(self):
        self.fichier_valide = "test_valide.csv"
        with open(self.fichier_valide, "w", encoding="utf-8") as f:
            f.write("1;Article A;10.5\n")
            f.write("2;Article B;20\n")
            f.write("\n")
            f.write("3;Article C;30.0\n")

        self.fichier_prix_texte = "test_prix_texte.csv"
        with open(self.fichier_prix_texte, "w", encoding="utf-8") as f:
            f.write("1;Article A;abc\n")

        self.fichier_prix_negatif = "test_prix_negatif.csv"
        with open(self.fichier_prix_negatif, "w", encoding="utf-8") as f:
            f.write("1;Article A;-5\n")

        self.fichier_colonnes_invalides = "test_colonnes_invalides.csv"
        with open(self.fichier_colonnes_invalides, "w", encoding="utf-8") as f:
            f.write("1;Trop;De;Colonnes;Ici\n")

    def tearDown(self):
        for f in [
            self.fichier_valide,
            self.fichier_prix_texte,
            self.fichier_prix_negatif,
            self.fichier_colonnes_invalides,
        ]:
            if os.path.exists(f):
                os.remove(f)

    def test_csv_valide(self):
        articles = charger_csv(self.fichier_valide)
        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0]["id"], "1")
        self.assertEqual(articles[0]["nom"], "Article A")

    def test_fichier_introuvable(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("inexistant.csv")

    def test_prix_texte(self):
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.fichier_prix_texte)

    def test_prix_negatif(self):
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.fichier_prix_negatif)

    def test_colonnes_invalides(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.fichier_colonnes_invalides)


if __name__ == "__main__":
    unittest.main()
