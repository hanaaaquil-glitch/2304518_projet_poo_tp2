from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QScrollArea,
    QDialog,
    QLineEdit,
    QPushButton,
    QHBoxLayout,
    QMessageBox,
)

from StockageJson import StockageJson


class FenetreAgenda(QWidget):
    def __init__(self, fichier=None):
        super().__init__()

        self.setWindowTitle("Mon coffre-fort")
        self.resize(600, 450)

        self.storage = StockageJson(fichier)
        self.entrees = []
        self.entree_modifiee = None
        self.chargement_reussi = False
        self.erreur_chargement = ""
        try:
            self.entrees = self.storage.charger()
            self.chargement_reussi = True

        except ValueError as erreur:
            self.erreur_chargement = (
                f"Les données sont invalides : {erreur}"
            )

        except Exception as erreur:
            self.erreur_chargement = (
                f"Impossible de lire le fichier : {erreur}"
            )

        self.init_ui()

