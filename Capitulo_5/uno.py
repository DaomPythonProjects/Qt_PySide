import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QPushButton, QDialog, QLabel, QDialogButtonBox)


# 1. Crear nuestra clase de diálogo personalizada heredando de QDialog
class DialogoPersonalizado(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Mi Propio Diálogo")  #
        self.resize(240, 120)  #

        # Layout y widgets para el diálogo
        layout = QVBoxLayout(self)  #
        etiqueta = QLabel("Este es un diálogo personalizado.")  #
        layout.addWidget(etiqueta)

        # 2. Crear la caja de botones estándar
        botones = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)  #

        # 3. Conectar las señales de la caja de botones a los slots del diálogo
        botones.accepted.connect(self.accept)  #
        botones.rejected.connect(self.reject)  #

        layout.addWidget(botones)  #


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Lanzador de Diálogos")

        self.boton = QPushButton("Abrir Diálogo")
        self.boton.clicked.connect(self.abrir_dialogo)
        self.setCentralWidget(self.boton)

    def abrir_dialogo(self):
        # 4. Crear una instancia y ejecutar el diálogo
        dialogo = DialogoPersonalizado(self)

        # 5. Capturar y analizar la respuesta
        resultado = dialogo.exec()

        if resultado == QDialog.Accepted:
            print("El diálogo ha sido ACEPTADO.")  #
        else:
            print("El diálogo ha sido RECHAZADO.")  #


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())