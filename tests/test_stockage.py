from datetime import date
from pathlib import Path

import pytest

from app.core.FabriqueEcheance import FabriqueEcheance
from app.core.agenda import Agenda
from app.core.echeance import EcheanceInvalideError
from app.core.historique import Action
from app.core.serviceAgenda import ServiceAgenda
from app.core.StockageJson import StockageError, StockageJson


class StockageEnEchec(StockageJson):
    def sauvegarder(self, agenda: Agenda) -> None:
        raise StockageError("Écriture refusée.")


def test_recharger_agenda() -> None:
    chemin = Path("tests/agenda_test_rechargement.json")
    stockage = StockageJson(chemin)
    stockage.sauvegarder(Agenda())
    service = ServiceAgenda(stockage)

    assert service.lister_echeances() == []

    identifiant = service.ajouter("travail", "TP2", "POO2", date(2026, 12, 20))
    service.changer_statut(identifiant, True)

    service_recharge = ServiceAgenda(StockageJson(chemin))
    travail = service_recharge.lister_echeances()[0]
    historique = service_recharge.lister_historique()

    assert travail.id == identifiant
    assert travail.titre == "TP2"
    assert travail.terminee is True
    assert len(historique) == 2
    assert historique[0].action == Action.TERMINEE
    assert historique[1].action == Action.AJOUT


def test_echec_sauvegarde() -> None:
    chemin = Path("tests/agenda_test_echec.json")
    stockage = StockageJson(chemin)
    stockage.sauvegarder(Agenda())
    service = ServiceAgenda(stockage)
    identifiant = service.ajouter("travail", "TP2", "POO2", date(2026, 12, 20))

    service_en_echec = ServiceAgenda(StockageEnEchec(chemin))

    with pytest.raises(StockageError):
        service_en_echec.changer_statut(identifiant, True)

    assert service_en_echec.lister_echeances()[0].terminee is False
    assert len(service_en_echec.lister_historique()) == 1

    agenda_recharge = StockageJson(chemin).charger()
    assert agenda_recharge.lister_echeances()[0].terminee is False
    assert len(agenda_recharge.lister_historique()) == 1


def test_fichier_invalide() -> None:
    chemin = Path("tests/agenda_test_invalide.json")

    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write("pas json")

    with pytest.raises(StockageError):
        StockageJson(chemin).charger()

def test_type_invalide() -> None:
    with pytest.raises(EcheanceInvalideError):
        FabriqueEcheance.creer( "nom","1","TP2","POO",date(2026, 12, 20))
