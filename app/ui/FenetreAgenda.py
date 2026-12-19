from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QPushButton, QHBoxLayout, QLabel, QMainWindow, QVBoxLayout, QScrollArea, QDialog, \
    QMessageBox, QCheckBox, QStackedWidget, QProgressBar

from app.core.echeance import Echeance, EcheanceInvalideError
from app.core.StockageJson import StockageError
from app.core.agenda import AgendaError
from app.core.serviceAgenda import ServiceAgenda
from app.ui.dialogueEcheance import DialogueEcheance


class LigneEcheanceWidget(QWidget):

    modification_demandee = Signal(object)
    suppression_demandee = Signal(object)
    statut_demande = Signal(object)

    def __init__(self, echeance: Echeance) -> None:
        super().__init__()
        self.echeance = echeance

        statut = "Terminée" if echeance.terminee else "À faire"
        texte = (
            f"{echeance.date.isoformat()} | {echeance.cours} | "
            f"{echeance.type_libelle()} : {echeance.titre} | {statut}"
        )

        bouton_modifier = QPushButton("Modifier")
        bouton_supprimer = QPushButton("Supprimer")
        texte_bouton = "Remettre à faire" if echeance.terminee else "Terminer"
        bouton_statut = QPushButton(texte_bouton)

        bouton_modifier.clicked.connect(self.demander_modification)
        bouton_supprimer.clicked.connect(self.demander_suppression)
        bouton_statut.clicked.connect(self.demander_statut)

        layout = QHBoxLayout(self)
        layout.addWidget(QLabel(texte))
        layout.addWidget(bouton_modifier)
        layout.addWidget(bouton_supprimer)
        layout.addWidget(bouton_statut)

    def demander_modification(self) -> None:
        self.modification_demandee.emit(self.echeance)

    def demander_suppression(self) -> None:
        self.suppression_demandee.emit(self.echeance)

    def demander_statut(self) -> None:
        self.statut_demande.emit(self.echeance)



class FenetreAgenda(QMainWindow):
    def __init__(self, service: ServiceAgenda | None, erreur_chargement: str = "") -> None:
        super().__init__()
        self.service = service
        self.setWindowTitle("Mes remises")
        self.resize(800, 600)

        contenu = QWidget()
        layout = QVBoxLayout(contenu)

        self.message = QLabel(erreur_chargement)
        layout.addWidget(self.message)

        bouton_ajouter = QPushButton("Ajouter")
        bouton_ajouter.clicked.connect(self.ouvrir_ajout)
        bouton_ajouter.setEnabled(service is not None)
        layout.addWidget(bouton_ajouter)

        self.filtre_semaine = QCheckBox("A faire cette semaine")
        self.filtre_semaine.clicked.connect(self.rafraichir)
        self.filtre_semaine.setEnabled(service is not None)
        layout.addWidget(self.filtre_semaine)

        bouton_statistiques = QPushButton("Statistiques")
        bouton_statistiques.clicked.connect(self.ouvrir_stat)
        bouton_statistiques.setEnabled(service is not None)
        layout.addWidget(bouton_statistiques)

        bouton_historiques = QPushButton("Historiques")
        bouton_historiques.clicked.connect(self.ouvrir_historique)
        bouton_historiques.setEnabled(service is not None)
        layout.addWidget(bouton_historiques)

        self.zone = QScrollArea()
        self.zone.setWidgetResizable(True)
        layout.addWidget(self.zone)
        self.setCentralWidget(contenu)

        if service is not None:
            self.rafraichir()

    def rafraichir(self) -> None:
        if self.service is None:
            return

        contenu = QWidget()
        layout = QVBoxLayout(contenu)
        if self.filtre_semaine.isChecked():
            echeances = self.service.lister_semaine()
        else:
            echeances = self.service.lister_echeances()

        for echeance in echeances:
            ligne = LigneEcheanceWidget(echeance)
            ligne.modification_demandee.connect(self.ouvrir_formulaire)
            ligne.suppression_demandee.connect(self.supprimer)
            ligne.statut_demande.connect(self.changer_statut)
            layout.addWidget(ligne)

        layout.addStretch()
        self.zone.setWidget(contenu)

        if echeances:
            self.message.setText("")
        else:
            self.message.setText("Aucune échéance à afficher.")

    def ouvrir_ajout(self) -> None:
        self.ouvrir_formulaire()

    def ouvrir_formulaire(self, echeance: Echeance | None = None) -> None:
        if self.service is None:
            return

        dialogue = DialogueEcheance(self, echeance)
        dialogue.exec()
        if not dialogue.valide:
            return

        type_echeance = dialogue.champ_type.currentText()
        titre = dialogue.champ_titre.text()
        cours = dialogue.champ_cours.text()
        jour = dialogue.lire_date()

        try:
            if echeance is None:
                self.service.ajouter(type_echeance, titre, cours, jour)
            else:
                self.service.modifier(
                    echeance.id, type_echeance, titre, cours, jour
                )
        except (AgendaError, EcheanceInvalideError, StockageError) as erreur:
            self.message.setText(str(erreur))
            return

        self.rafraichir()

    def supprimer(self, echeance: Echeance) -> None:
        if self.service is None:
            return

        reponse = QMessageBox.question(
            self,
            "Supprimer une échéance",
            f"Veux-tu supprimer « {echeance.titre} » ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if reponse != QMessageBox.StandardButton.Yes:
            return

        try:
            self.service.supprimer(echeance.id)
        except (AgendaError, StockageError) as erreur:
            self.message.setText(str(erreur))
            return

        self.rafraichir()

    def changer_statut(self, echeance: Echeance) -> None:
        if self.service is None:
            return

        try:
            self.service.changer_statut(echeance.id, not echeance.terminee)
        except (AgendaError, StockageError) as erreur:
            self.message.setText(str(erreur))
            return

        self.rafraichir()

    def ouvrir_stat(self) -> None:
        if self.service is None:
            return

        comptes = self.service.compter_a_faire_par_cours()
        if not comptes:
            self.ouvrir_liste("Statistique", ["Aucun échéance a faire"])
            return
        dialogue = QDialog(self)
        dialogue.setWindowTitle("Statistiques")
        dialogue.resize(500,200)

        layout = QVBoxLayout(dialogue)
        maximum = max(comptes.values())

        for cours in sorted(comptes):
            nombre = comptes[cours]

            layout.addWidget(QLabel(cours))
            barre = QProgressBar()
            barre.setRange(0, maximum)
            barre.setValue(nombre)
            barre.setFormat(str(nombre))

            layout.addWidget(barre)
        bouton_fermer = QPushButton("Fermer")
        bouton_fermer.clicked.connect(dialogue.close)
        layout.addWidget(bouton_fermer)
        dialogue.exec()

    def ouvrir_historique(self) -> None:
        if self.service is None:
            return
        lignes: list[str] = []
        for operation in self.service.lister_historique():
            heure = operation.horodatage.strftime("%d/%m/%Y %H:%M")
            action = operation.action.value
            lignes.append(f"{heure} | {action} | {operation.titre_echeance}")

        if not lignes:
            lignes.append("Aucune opération enregistrée.")

        self.ouvrir_liste("Historique", lignes)

    def ouvrir_liste(self, titre: str, lignes: list[str]) -> None:
        dialogue = QDialog(self)
        dialogue.setWindowTitle(titre)
        dialogue.resize(500,300)

        contenu = QWidget()
        liste = QVBoxLayout(contenu)

        for texte in lignes:
            liste.addWidget(QLabel(texte))

        liste.addStretch()
        zone = QScrollArea()
        zone.setWidgetResizable(True)
        zone.setWidget(contenu)

        layout = QVBoxLayout(dialogue)
        layout.addWidget(zone)

        bouton_fermer = QPushButton("Fermer")
        bouton_fermer.clicked.connect(dialogue.close)
        layout.addWidget(bouton_fermer)
        dialogue.exec()
