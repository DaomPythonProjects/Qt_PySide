import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QPushButton,
                               QDialog, QDialogButtonBox, QVBoxLayout)
from PySide6.QtCore import QTranslator, QLibraryInfo, QLocale


# --- Diálogo simple que usaremos ---
class MiDialogo(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Diálogo de Prueba")
        layout = QVBoxLayout(self)
        botones = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        botones.accepted.connect(self.accept)
        botones.rejected.connect(self.reject)
        layout.addWidget(botones)


# --- Ventana principal ---
class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Traducciones Automáticas")
        boton = QPushButton("Abrir Diálogo")
        boton.clicked.connect(self.abrir_dialogo)
        self.setCentralWidget(boton)

    def abrir_dialogo(self):
        dialogo = MiDialogo(self)
        dialogo.exec()


# --- Bloque principal de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 1. Crear una instancia de QTranslator
    traductor = QTranslator(app)  #

    # 2. Obtener la ruta de las traducciones estándar de Qt con el método de Qt6
    ruta_traducciones = QLibraryInfo.location(QLibraryInfo.TranslationsPath)

    # 3. Cargar el archivo de traducción deseado (español en este caso)
    # Qt busca un archivo llamado "qt_es.qm" en la ruta proporcionada.
    if traductor.load(QLocale.system(), "qt", "_", ruta_traducciones):  #
        # 4. Instalar el traductor en la aplicación
        app.installTranslator(traductor)  #

    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())