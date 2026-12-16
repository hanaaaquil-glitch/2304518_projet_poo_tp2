import json
from datetime import date, datetime
from pathlib import Path

from app.core import FabriqueEcheance, echeance, historique
from app.core.agenda import Agenda
from app.core.echeance import Echeance
from app.core.historique import Operation, Action


class StockageError(Exception):
    pass
class StockageAgenda:
    """Le fichier de deonnées ne peut pas etre lu ou sauvegarde dans le fichier json"""

    def charger(self):
        pass

    def sauvegarder(self, copie):
        pass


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
            lignes_historique = donnees["historique"]
            if not isinstance(lignes_echeances, list):
                raise ValueError("Les échéances doivent être une liste.")
            if not isinstance(lignes_historique, list):
                raise ValueError("L'historique doit être une liste.")

            echeances: list[Echeance] = []
            for ligne in lignes_echeances:
                if not isinstance(ligne, dict):
                    raise ValueError("Une échéance est invalide.")

                champs = ("type", "id", "titre", "cours", "date")
                if any(not isinstance(ligne.get(champ), str) for champ in champs):
                    raise ValueError("Un champ de l'échéance est invalide.")
                if not isinstance(ligne.get("terminee"), bool):
                    raise ValueError("Le statut de l'échéance est invalide.")

                echeance = FabriqueEcheance.creer(
                    ligne["type"],
                    ligne["id"],
                    ligne["titre"],
                    ligne["cours"],
                    date.fromisoformat(ligne["date"]),
                    ligne["terminee"],
                )
                echeances.append(echeance)

            historique: list[Operation] = []
            for ligne in lignes_historique:
                if not isinstance(ligne, dict):
                    raise ValueError("Une opération est invalide.")
                if not isinstance(ligne.get("titre_echeance"), str):
                    raise ValueError("Le titre dans l'historique est invalide.")

                operation = Operation(
                    datetime.fromisoformat(ligne["horodatage"]),
                    Action(ligne["action"]),
                    ligne["titre_echeance"],
                )
                historique.append(operation)

            return Agenda(echeances, historique)

        except FileNotFoundError:
            return Agenda()
        except (OSError, ValueError, KeyError, TypeError) as erreur:
            raise StockageError(f"Impossible de charger l'agenda : {erreur}") from erreur


    def sauvegarder(self, agenda: Agenda) -> None:
        echeances = []
        for echeance in agenda.lister_echeances():
            echeances.append({
                "id": echeance.id,
                "titre": echeance.titre,
                "cours": echeance.cours,
                "date": echeance.date.isoformat(),
                "type": echeance.type_libelle(),
                "terminee": echeance.terminee,
            })

        historique = []
        for operation in reversed(agenda.lister_historique()):
            historique.append({
                "horodatage": operation.horodatage.isoformat(),
                "action": operation.action.value,
                "titre_echeance": operation.titre_echeance,
            })

        donnees = {"echeances": echeances, "historique": historique}
        temporaire = Path(str(self.chemin) + ".tmp")

        try:
            with open(temporaire, "w", encoding="utf-8") as fichier:
                json.dump(donnees, fichier, ensure_ascii=False, indent=4)

            temporaire.replace(self.chemin)
        except OSError as erreur:
            raise StockageError(f"Impossible de sauvegarder l'agenda : {erreur}")