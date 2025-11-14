import logging
from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
)

logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
)

if __name__ == "__main__":
    chemin = "articles.csv"

    try:
        articles = charger_csv(chemin)
        print("Import CSV réussi :")
        for art in articles:
            print(f"- {art['id']} | {art['nom']} | {art['prix']:.2f} €")

    except FichierIntrouvableException as e:
        print("Erreur : le fichier est introuvable.")
        logging.error(str(e))

    except PrixNegatifException as e:
        print("Erreur sur le prix dans le fichier.")
        logging.error(str(e))

    except LigneInvalideException as e:
        print("Erreur de format dans une ligne du fichier.")
        logging.error(str(e))

    except CsvException as e:
        print("Erreur CSV.")
        logging.error(str(e))

    except Exception as e:
        print("Erreur inattendue.")
        logging.exception(e)
