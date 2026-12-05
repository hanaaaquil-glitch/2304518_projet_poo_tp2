from abc import ABC, abstractmethod
from datetime import date as Date


class EcheanceInvalideError(ValueError):
    """Une donnée de l'échéance est invalide."""


class Echeance(ABC):
    def __init__(
        self,
        id_echeance: str,
        titre: str,
        cours: str,
        date_echance: Date,
        terminee: bool = False,) -> None:
        self._id_echance = id_echeance
        self.titre = titre
        self.cours = cours
        self.date = date_echance
        self._terminee = terminee

    @property
    def id(self) -> str:
        return self._id_echance

    @property
    def titre(self) -> str:
        return self._titre

    @titre.setter
    def titre(self, valeur: str) -> None:
        valeur = valeur.strip()
        if not valeur:
            raise EcheanceInvalideError("Le titre est obligatoire.")
        self._titre = valeur

    @property
    def cours(self) -> str:
        return self._cours

    @cours.setter
    def cours(self, valeur: str) -> None:
        valeur = valeur.strip()
        if not valeur:
            raise EcheanceInvalideError("Le nom du cours est obligatoire.")
        self._cours = valeur

    @property
    def date(self) -> Date:
        return self._date

    @date.setter
    def date(self, valeur: Date) -> None:
        if type(valeur) is not Date:
            raise EcheanceInvalideError("La date doit être valide.")
        self._date = valeur

    @property
    def terminee(self) -> bool:
        return self._terminee

    def marquer_terminee(self) -> None:
        self._terminee = True

    def marquer_a_faire(self) -> None:
        self._terminee = False

    @abstractmethod
    def type_libelle(self) -> str:
        pass


class Travail(Echeance):
    def type_libelle(self) -> str:
        return "Travail"


class Examen(Echeance):
    def type_libelle(self) -> str:
        return "Examen"