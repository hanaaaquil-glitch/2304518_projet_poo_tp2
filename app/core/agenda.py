from datetime import date, datetime, timedelta
from app.core.echeance import Echeance
from app.core.historique import Action , Operation


class AgendaError(ValueError):
    """Une opération de l'agenda est invalide."""


class Agenda :
    def __init__(self, echeances:list[Echeance] | None = None,
                 historique: list[Operation] | None = None,) -> None:

        self._echeances: list[Echeance] = list(echeances or []) ## soit commence avec un echeance sinon la liste est vide
        self._historique: list[Operation] = list(historique or [])

        identifiants = {echeance.id for echeance in self._echeances} ## verifie les iden des echeances
        if len(identifiants) != len(self._echeances):
            raise AgendaError("Deux échéances ont le meme identifiant .")

    def ajouter(self, echeance: Echeance) -> None:
        for element in self._echeances:
            if element.id == echeance.id: #verifie si l'echeance n,est pas deja present
                raise AgendaError("Cet identifiant est déja uitilisé")
        self._echeances.append(echeance) ## sinon je l'ajoute
        self._noter_operation(Action.AJOUT, echeance.titre)

    def modifier(self, echeance: Echeance) -> None:
        indice = self._trouver_indice(echeance.id)  # je cherche l'echeance en premier
        self._echeances[indice] = echeance
        self._noter_operation(Action.MODIFICATION, echeance.titre)

    def supprimer(self, id_echeance: str) -> None:
        indice = self._trouver_indice(id_echeance)
        echeance = self._echeances.pop(indice) # supprimer mais sera renvoyer pour qu eje pa stock dans une variable
        self._noter_operation(Action.SUPPRESSION, echeance.titre)

    def obtenir(self, id_echeance: str) -> Echeance:
        indice = self._trouver_indice(id_echeance)
        return self._echeances[indice]

    def changer_statut(self, id_echeance: str, terminee: bool) -> bool:
        indice = self._trouver_indice(id_echeance)
        echeance = self._echeances[indice]
        if echeance.terminee == terminee:
            return False
        if terminee:
            echeance.marquer_terminee()
            action = Action.TERMINEE

        else:
            echeance.marquer_a_faire()
            action = Action.REMISE_A_FAIRE

        self._noter_operation(action, echeance.titre)
        return True

    def lister_echeances(self) -> list[Echeance]:
        return sorted(self._echeances,
                      key=lambda echeance:(echeance.date, echeance.cours.lower()),
                      )

    def lister_semaine(self, aujourd_hui: date, dimanche: date) -> list[Echeance]:
            resultats: list[Echeance] = []
            for echeance in self.lister_echeances():
                if not echeance.terminee and aujourd_hui <= echeance.date <= dimanche:
                    resultats.append(echeance)
            return resultats

    def compter_a_faire_par_cours(self) -> dict[str, int]:
        comptes: dict[str, int] = {}

        for echeance in self._echeances:
            if not echeance.terminee:
                cours = echeance.cours
                if cours in comptes:
                    comptes[cours] += 1
                else:
                    comptes[cours] = 1
        return comptes

    def lister_historique(self) -> list[Operation]:
        return list(reversed(self._historique))

    def _trouver_indice(self, id_echeance: str) -> int:
        for indice, echeance in enumerate(self._echeances):
            if echeance.id == id_echeance:
                return indice
        raise AgendaError("Échéance intouvable")


    def _noter_operation(self, action: Action, titre: str) -> None:
        operation = Operation(datetime.now(), action, titre)
        self._historique.append(operation)





