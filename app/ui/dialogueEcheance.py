from datetime import date

from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDialog,
    QFormLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QWidget,
)

from app.core.echeance import Echeance


class DialogueEcheance(QDialog):
    def __init__(
        self, parent: QWidget, echeance: Echeance | None = None
    ) -> None:
        super().__init__(parent)
        self.valide: bool = False
        self.setWindowTitle("Ajouter une échéance")

        self.champ_titre = QLineEdit()
        self.champ_cours = QLineEdit()
        self.champ_date = QDateEdit()
        self.champ_date.setCalendarPopup(True)
        self.champ_date.setDate(QDate.currentDate())

        self.champ_type = QComboBox()
        self.champ_type.addItems(["Travail", "Examen"])
        self.message = QLabel()

        bouton_enregistrer = QPushButton("Enregistrer")
        bouton_annuler = QPushButton("Annuler")
        bouton_enregistrer.clicked.connect(self.valider)
        bouton_annuler.clicked.connect(self.reject)

        layout = QFormLayout(self)
        layout.addRow("Titre", self.champ_titre)
        layout.addRow("Cours", self.champ_cours)
        layout.addRow("Date", self.champ_date)
        layout.addRow("Type", self.champ_type)
        layout.addRow(self.message)
        layout.addRow(bouton_enregistrer, bouton_annuler)

        if echeance is not None:
            self.setWindowTitle("Modifier une échéance")
            self.champ_titre.setText(echeance.titre)
            self.champ_cours.setText(echeance.cours)
            self.champ_type.setCurrentText(echeance.type_libelle())
            jour = echeance.date
            self.champ_date.setDate(QDate(jour.year, jour.month, jour.day))

    def valider(self) -> None:
        if not self.champ_titre.text().strip():
            self.message.setText("Entre un titre.")
            return

        if not self.champ_cours.text().strip():
            self.message.setText("Entre le nom du cours.")
            return
        self.valide = True
        self.accept()


    def lire_date(self) -> date:
        jour = self.champ_date.date()
        return date(jour.year(), jour.month(), jour.day())