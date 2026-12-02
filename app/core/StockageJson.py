import json


class StockageJson:
    def __init__(self, fichier: str = "mes_remises.json") -> None:
        self.fichier = fichier

    def charger(self) -> dict[str, list[dict[str, object]]]:
        try:
            with open(self.fichier, "r", encoding="utf-8") as fichier:
                donnees = json.load(fichier)

        except FileNotFoundError:
            return {"echeances": [], "historique": []}


        if not isinstance(donnees, dict):
            raise ValueError("Le fichier doit contenir un objet JSON.")

        for nom_liste in ("echeances", "historique"):
            elements = donnees.get(nom_liste)

            if not isinstance(elements, list):
                raise ValueError(f"« {nom_liste} » doit être une liste.")

            if any(not isinstance(element, dict) for element in elements):
                raise ValueError(
                    f"Chaque élément de « {nom_liste} » doit être un objet JSON."
                )

        return donnees

    def sauvegarder(
        self, donnees: dict[str, list[dict[str, object]]]
    ) -> None:
        with open(self.fichier, "w", encoding="utf-8") as fichier:
            json.dump(donnees, fichier, ensure_ascii=False, indent=4)