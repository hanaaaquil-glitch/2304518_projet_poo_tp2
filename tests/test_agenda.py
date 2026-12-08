from datetime import date

from app.core.agenda import Agenda
from app.core.echeance import Travail
from app.core.historique import Action



def test_modification_et_historique() -> None:
    agenda = Agenda()
    jour = date(2026,12,10)
    agenda.ajouter(Travail("1", "TP2", "POO2", jour))
    agenda.modifier(Travail("1", "TP2 final", "POO2", jour))

    travail = agenda.lister_echeances()[0]
    assert travail.id == "1"
    assert travail.titre == "TP2 final"

    historique = agenda.lister_historique()
    assert historique[0].action == Action.MODIFICATION
    assert historique[1].titre_echeance == "TP2"


def test_statut_sans_doublon() -> None:
    agenda = Agenda()
    agenda.ajouter(Travail("1", "TP2", "POO2", date(2026, 12, 10)))

    assert agenda.changer_statut("1", True) is True
    assert agenda.changer_statut("1", True) is False

    historique = agenda.lister_historique()
    assert len(historique) == 2 ##demande au prof si c,est correct
    assert historique[0].action == Action.TERMINEE

def test_supprimer_travail() -> None:
    agenda = Agenda()
    agenda.ajouter(Travail("1", "TP2", "POO2", date(2026, 12, 10)))

    agenda.supprimer("1")

    assert agenda.lister_echeances() == []
    assert agenda.lister_historique()[0].action == Action.SUPPRESSION
