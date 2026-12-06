from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class Action(Enum):
    AJOUT = "ajout"
    MODIFICATION = "modification"
    SUPPRESSION = "suppression"
    TERMINEE = "terminee"
    REMISE_A_FAIRE = "remise a faire"

@dataclass(frozen=True)
class Operation:
    horodatage: datetime
    action: Action
    titre_echeance: str