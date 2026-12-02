from abc import ABC
from datetime import date as Date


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

