import json
from pathlib import Path

from app.core.agenda import Agenda
from app.core.echeance import Echeance


class StockageError(Exception):
    pass
class StockageAgenda:
    """Le fichier de deonnées ne peut pas etre lu ou sauvegarde dans le fichier json"""


class StockageJson:
    def __init__(self, fichier: str | Path = "mes_remises.json") -> None:
        self.chemin: Path = Path(fichier)

    def charger(self) -> Agenda:
        try:
            with self.chemin.open("r", encoding="utf-8") as fichier:
                donnees = json.load(fichier)

        if not isinstance(donnees, dict):
            raise ValueError("Le fichier doit contenir un objet JSON.")
        lignes_echeances = donnees["echeances"]
        lignes_historiques = donnees["historiques"]
        if not isinstance(lignes_echeances, list):
            raise ValueError("Les echeances doivent etre une liste")
        if not isinstance(lignes_historiques, list):
            raise ValueError("Les historiques doivent etre une liste")

        echeances: list[Echeance] = []
        for ligne in lignes_echeances:
            if not isinstance(ligne, dict):
                raise ValueError("Une échéance est invalide.")

    def sauvegarder(
        self, donnees: dict[str, list[dict[str, object]]]
    ) -> None:
        with open(self.fichier, "w", encoding="utf-8") as fichier:
            json.dump(donnees, fichier, ensure_ascii=False, indent=4)