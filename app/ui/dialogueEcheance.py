from datetime import date

from PySide6.QtCore import QDate
from PySide6.QtWidgets import QDialog, QWidget, QLabel, QLineEdit, QComboBox, QPushButton, QVBoxLayout, QFormLayout

from app.core.echeance import Echeance


class DialogueEcheance(QDialog):
    def __init__(self, parent:QWidget, echeance: Echeance | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Ajouter une échéance")

        self.champ_title = QLineEdit()
        self.champ_cours = QLineEdit()
        self.champ_date = QLineEdit()
        self.champ_date.setCalendarPopup(True) #verifie avec le prof
        self.champ_date.setDate(QDate.currentDate())

        self.champ_type = QComboBox()
        self.champ_type.addItems(["Travsil", "Examen"])
        self.message = QLabel()

        bouton_enregistrer = QPushButton("Enregistrer")
        bouton_annuler = QPushButton("Annuler")
        bouton_enregistrer.clicked.connect(self.valider)
        bouton_annuler.clicked.connect(self.reject)

        layout = QFormLayout(self)
        layout.addRow("Titre", self.champ_title)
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
             self.message.setText("entrez un titre svp")
             return
         if not self.champ_cours.text().strip():
             self.message.setText("entrez un cours svp")
             return
         self.accept()

    def lire_date(self) -> date:
        jour = self.champ_date.date()
        return date(jour.year, jour.month, jour.day)

