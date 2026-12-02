from PySide6.QtWidgets import QLabel, QMainWindow, QVBoxLayout, QWidget


class FenetreAgenda(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Mes remises")
        self.resize(600, 450)
        self.init_ui()

    def init_ui(self) -> None:
        contenu = QWidget()
        layout = QVBoxLayout(contenu)

        layout.addWidget(QLabel("Mes remises"))
        self.message = QLabel("Aucune échéance à afficher.")
        layout.addWidget(self.message)

        self.setCentralWidget(contenu)