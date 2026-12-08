from app.core.echeance import Echeance
from app.core.historique import Action , Operation


class AgendaError(ValueError):
    """Une opération de l'agenda est invalide"""


class Agenda :
    def __init__(self) -> None:
        self._echeances: list[Echeance] = []
        self._historique: list[Operation] = []

    def ajouter(self, echeance: Echeance) -> None:
        for element in self._echeances:
            if element.id == echeance.id:
                raise AgendaError("Cet identifiant est déja uitilisé")
        self._echeances.append(echeance)
        self._noter_operation(Action.AJOUT, echeance.titre)

    def modifier(self, echeance: Echeance) -> None:
        indice = self._trouver_indice(echeance.id)
        self._echeances[indice] = echeance
        self._noter_operation(Action.MODIFICATION, echeance.titre)

    def supprimer(self, id_echeance: Echeance) -> None:
        indice = self._trouver_indice(id_echeance.id)
        echeance = self._echeances.pop(indice)
        self._noter_operation(Action.SUPPRESSION, echeance.titre)



    def _noter_operation(self, AJOUT, titre):
        pass

    def _trouver_indice(self, id):
        pass



