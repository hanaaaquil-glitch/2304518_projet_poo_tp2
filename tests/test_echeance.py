from datetime import date

import pytest

from app.core.echeance import Examen, Travail, EcheanceInvalideError


def test_travail_date_passee() -> None:
    travail = Travail("1", "TP2", "POO2", date(2026, 11, 30))

    assert travail.id == "1"
    assert travail.titre == "TP2"
    assert travail.cours == "POO2"
    assert travail.date == date(2026, 11, 30)
    assert travail.type_libelle() == "Travail"
    assert travail.terminee is False


def test_changement_statut_examen() -> None:
    examen = Examen("2", "Examen final", "POO2", date(2026, 12, 5))

    assert examen.titre == "Examen final"
    assert examen.type_libelle() == "Examen"

    examen.marquer_terminee()
    assert examen.terminee is True

    examen.marquer_a_faire()
    assert examen.terminee is False

def test_titre_vide() -> None:
    with pytest.raises(EcheanceInvalideError):
        Travail("1"," ", "POO", date(2026, 11, 30))

def test_cours_vide() -> None:
    with pytest.raises(EcheanceInvalideError):
        Travail("1", "TP2", "   ", date(2026, 12, 20))

def test_date_invalide() -> None:
    with pytest.raises(EcheanceInvalideError):
        Travail("1", "Tp2", "POO","20 décembre") # devrait affiché une erreur



