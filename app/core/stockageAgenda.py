from typing import Protocol

from app.core.agenda import Agenda

# contract demandé , je l,utilkise pour la sauvegarde
class StockageAgenda(Protocol):
    def charger(self) -> Agenda:
        ... #lecture et ecriture

    def sauvegarder(self, agenda: Agenda) -> None:
        ...



