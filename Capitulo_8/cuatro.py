import sys
import qtawesome as qta  # Importar la librería
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton

class VentanaIconosAwesome(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Icono de Qtawesome")

        # Crear un icono de Font Awesome, especificando un color
        icono_awesome = qta.icon('fa5s.save', color='lightblue')

        # Asignar el icono a un botón
        boton = QPushButton(icono_awesome, " Guardar con Estilo")
        self.setCentralWidget(boton)

# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaIconosAwesome()
    ventana.show()
    sys.exit(app.exec())