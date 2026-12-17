import sys

from PySide6.QtWidgets import QApplication

from app.core.serviceAgenda import ServiceAgenda
from app.core.StockageJson import StockageError, StockageJson
from app.ui.FenetreAgenda import FenetreAgenda


def main() -> int:
    application = QApplication(sys.argv)

    try:
        service = ServiceAgenda(StockageJson())
    except StockageError as erreur:
        fenetre = FenetreAgenda(None, str(erreur))
    else:
        fenetre = FenetreAgenda(service)

    fenetre.show()
    return application.exec()


if __name__ == "__main__":
    sys.exit(main())