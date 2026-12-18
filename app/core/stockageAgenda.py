from typing import Protocol

from app.core.agenda import Agenda

class StockageAgenda(Protocol):
    def charger(self) -> Agenda:
        ...

    def sauvegarder(self, agenda: Agenda) -> None:
        ...



