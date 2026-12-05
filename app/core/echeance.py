from abc import ABC, abstractmethod
from datetime import date as Date


class EchanceInvalideError(ValueError):
    """Une donnée de l'échéance est invalide"""


class Echeance(ABC):
    def __init__(self , id_echance: str ,
                 titre: str , cours: str,
                 date_echance: Date,
                 terminee: bool = False ) -> None:
        self.id_echance = id_echance
        self.titre = titre
        self.cours = cours
        self.date_echance = date_echance
        self.terminee = terminee

    @property
    def id_echance(self) -> str:
        return self.id_echance

    @property
    def titre(self) -> str:
        return self.titre

    @titre.setter
    def titre(self,valeur: str) -> None:
        valeur = valeur.strip()
        if not valeur :
            raise EchanceInvalideError("Le titre est obligatoire")
        self._titre: str = valeur

    @property
    def cours(self) -> str:
        return self.cours
    @cours.setter
    def cours(self,valeur: str) -> None:
        valeur = valeur.strip()
        if not valeur:
            raise EchanceInvalideError("Le nom du cours est obligatoire")
        self._cours: str = valeur

    @property
    def date(self) -> Date:
        return self._date
    @date.setter
    def date(self,valeur: Date) -> None:
        if type(valeur) is not Date:
            raise EchanceInvalideError("Le date est obligatoire")
        self._date: Date = valeur

    @property
    def terminee(self) -> bool:
        return self._terminee
    def marquer_terminee(self) -> None:
        self._terminee = True
    def marquer_a_faire(self) -> None:
        self._terminee = False

    @abstractmethod
    def type_libelle(self) -> None:
        pass

class Travail(Echeance):
    def type_libelle(self) -> str:
        return "Travail"
class Examen(Echeance):
    def type_libelle(self) -> str:
        return "Examen"

