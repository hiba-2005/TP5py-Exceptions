import os

class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    if not os.path.exists(chemin):
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}")

    articles = []

    with open(chemin, encoding="utf-8") as f:
        for index, ligne in enumerate(f, start=1):
            ligne = ligne.strip()
            if not ligne:
                continue

            colonnes = ligne.split(";")
            if len(colonnes) != 3:
                raise LigneInvalideException(f"Ligne {index} invalide : nombre de colonnes incorrect.")

            id_str, nom, prix_str = [c.strip() for c in colonnes]

            if not id_str or not nom:
                raise LigneInvalideException(f"Ligne {index} invalide : id ou nom manquant.")

            prix_str = prix_str.replace(",", ".")
            try:
                prix = float(prix_str)
            except ValueError:
                raise PrixNegatifException(f"Ligne {index} invalide : prix non numérique.")

            if prix <= 0:
                raise PrixNegatifException(f"Ligne {index} invalide : prix négatif ou nul.")

            articles.append({"id": id_str, "nom": nom, "prix": prix})

    return articles
