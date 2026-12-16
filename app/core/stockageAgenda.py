from typing import Protocol

from app.core.agenda import Agenda

# contract demandé , je l'utilise pour la sauvegarde
class StockageAgenda(Protocol):
    def charger(self) -> Agenda:
        ... #lecture et ecriture

    def sauvegarder(self, agenda: Agenda) -> None:
        ...



