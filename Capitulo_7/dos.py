import sys
from random import randint
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QWidget, QVBoxLayout

class SubVentana(QWidget):
    """Subventana que muestra un número aleatorio para probar la persistencia."""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Subventana")
        self.layout = QVBoxLayout(self)
        # Se genera un número aleatorio solo al crear la instancia
        numero = randint(0, 100)
        self.label = QLabel(f"Mi número persistente es: {numero}")
        self.layout.addWidget(self.label)


class VentanaPrincipalSimple(QMainWindow):
    def __init__(self):
        super().__init__()

        # 1. Crear la instancia de la subventana inmediatamente
        self.subventana = SubVentana()

        # 2. Crear los botones
        self.boton_mostrar = QPushButton("Mostrar Subventana")
        self.boton_ocultar = QPushButton("Ocultar Subventana")

        # 3. Conectar directamente a los métodos de la instancia
        self.boton_mostrar.clicked.connect(self.subventana.show)
        self.boton_ocultar.clicked.connect(self.subventana.hide)

        # --- Layout ---
        layout = QVBoxLayout()
        layout.addWidget(self.boton_mostrar)
        layout.addWidget(self.boton_ocultar)
        widget_central = QWidget()
        widget_central.setLayout(layout)
        self.setCentralWidget(widget_central)


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipalSimple()
    ventana.show()
    sys.exit(app.exec())