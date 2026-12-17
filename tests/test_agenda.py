from datetime import date

import pytest

from app.core.agenda import Agenda, AgendaError
from app.core.echeance import Travail, EcheanceInvalideError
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

def test_filtre_semaine() -> None:
    agenda = Agenda()
    aujourd_hui = date(2026, 12, 16)
    dimanche = date(2026, 12, 20)

    agenda.ajouter(Travail("1", "En retard", "POO2", date(2026, 12, 15)))
    agenda.ajouter(Travail("2", "Pour aujourd'hui", "POO2", aujourd_hui))
    agenda.ajouter(Travail("3", "Déjà terminé", "POO2", aujourd_hui, True))
    agenda.ajouter(Travail("4", "Pour dimanche", "Web", dimanche))
    agenda.ajouter(Travail("5", "Pour lundi", "Web", date(2026, 12, 21)))

    resultats = agenda.lister_semaine(aujourd_hui,dimanche)

    assert len(resultats) == 2
    assert resultats[0].id == "2"
    assert resultats[1].id == "4"

def test_tri_par_date_et_cours() -> None:
    agenda = Agenda()
    jour = date(2026, 12, 20)

    agenda.ajouter(Travail("1", "TP Web", "Web", jour))
    agenda.ajouter(Travail("2", "TP philo", "algo", jour))
    agenda.ajouter(Travail("3", "TP précédent", "POO2", date(2026, 12, 19)))

    resultats = agenda.lister_echeances()

    assert resultats[0].id == "3"
    assert resultats[1].id == "2"
    assert resultats[2].id == "1"

def test_statistiques_par_cours() -> None:
    agenda = Agenda()
    jour = date(2026, 12, 20)

    assert agenda.compter_a_faire_par_cours() == {}

    agenda.ajouter(Travail("1", "Ancien TP", "POO2", date(2026, 12, 10)))
    agenda.ajouter(Travail("2", "Nouveau TP", "POO2", jour))
    agenda.ajouter(Travail("3", "TP terminé", "POO2", jour, True))
    agenda.ajouter(Travail("4", "TP Web", "Web", jour))

    assert agenda.compter_a_faire_par_cours() == {"POO2": 2, "Web": 1}

def test_identifiant_duplique() -> None:
    agenda = Agenda()
    jour = date(2026, 12, 20)

    agenda.ajouter(Travail("1", "TP Web", "Web", jour))

    with pytest.raises(AgendaError):
        agenda.ajouter(Travail("1", "TP2", "POO2", jour))

    assert len(agenda.lister_echeances()) == 1
    assert len(agenda.lister_historique()) == 1


def test_suppression_invalide() -> None:
    agenda = Agenda()
    with pytest.raises(AgendaError):
        agenda.supprimer("100")
    assert agenda.lister_historique() == []

