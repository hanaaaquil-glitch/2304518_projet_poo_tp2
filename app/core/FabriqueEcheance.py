from datetime import date

from app.core.echeance import (
    Echeance,
    EcheanceInvalideError,
    Examen,
    Travail,
)

class FabriqueEcheance:
    @staticmethod
    def creer (
            type_echeance: str,
            id_echeance: str,
            titre: str,
            cours: str,
            date_echeance: date,
            terminee: bool = False,
    ) -> Echeance:
        type_echeance = type_echeance.strip().lower()

        if type_echeance == "travail":
            return Travail(id_echeance, titre, cours, date_echeance, terminee)

        if type_echeance == "examen":
            return Examen(id_echeance, titre, cours, date_echeance, terminee)

        raise EcheanceInvalideError("Choisis Travail ou Examen")


