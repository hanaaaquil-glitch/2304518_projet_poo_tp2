import copy
from datetime import date, timedelta
from app.core.FabriqueEcheance import FabriqueEcheance
from app.core.agenda import Agenda
from app.core.echeance import Echeance
from app.core.historique import Operation
from app.core.stockageAgenda import StockageAgenda


class ServiceAgenda:
    def __init__(self, stockage: StockageAgenda) -> None:
        self._stockage: StockageAgenda = stockage
        self._agenda: Agenda = stockage.charger()

    def ajouter(self, type_echeance: str, titre: str, cours: str, jour: date) -> str:
        identifiants: list[str] = []
        for echeance in self._agenda.lister_echeances():
            identifiants.append(echeance.id)

        numero = 1 # commence par 1
        while str(numero) in identifiants:
            numero += 1

        id_echeance = str(numero)

        nouvelle = FabriqueEcheance.creer(
            type_echeance, id_echeance, titre, cours, jour
        )
        copie = copy.deepcopy(self._agenda)
        copie.ajouter(nouvelle)
        self._enregistrer(copie)
        return id_echeance

    def modifier(self,id_echeance: str,type_echeance: str,titre: str,cours: str,jour: date,) -> None:
        copie = copy.deepcopy(self._agenda)
        actuelle = copie.obtenir(id_echeance)

        modifiee = FabriqueEcheance.creer(
            type_echeance, id_echeance, titre, cours, jour, actuelle.terminee
        )

        copie.modifier(modifiee)
        self._enregistrer(copie)

    def supprimer(self, id_echeance: str) -> None:
        copie = copy.deepcopy(self._agenda)
        copie.supprimer(id_echeance)
        self._enregistrer(copie)

    def changer_statut(self, id_echeance: str, terminee: bool) -> bool:
        copie = copy.deepcopy(self._agenda)

        if not copie.changer_statut(id_echeance, terminee):
            return False

        self._enregistrer(copie)
        return True

    def lister_echeances(self) -> list[Echeance]:
        return copy.deepcopy(self._agenda.lister_echeances())

    def lister_historique(self) -> list[Operation]:
        return self._agenda.lister_historique()

    def _enregistrer(self, copie: Agenda) -> None:
        self._stockage.sauvegarder(copie)
        self._agenda = copie

    #reference : https://stackoverflow.com/questions/55600401/pandas-return-the-next-sunday-for-every-row/55600693#55600693
    def lister_semaine(self) -> list[Echeance]:
        aujourd_hui = date.today()
        jours_avant_dimanche = 6 - aujourd_hui.weekday()
        dimanche = aujourd_hui + timedelta(days=jours_avant_dimanche)

        echeances = self._agenda.lister_semaine(aujourd_hui, dimanche)
        return copy.deepcopy(echeances)

    def compter_a_faire_par_cours(self) -> dict[str ,int]:
        return self._agenda.compter_a_faire_par_cours()