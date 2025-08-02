import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QPushButton, QLabel
)

# Definición de la clase para la subventana (hereda de QWidget)
class Subventana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mi Subventana")
        self.resize(240, 120)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Soy una subventana"))
        self.setLayout(layout)


# Clase para la ventana principal
class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ventana Principal")

        # Botón para mostrar la subventana
        boton = QPushButton("Mostrar Subventana")
        boton.clicked.connect(self.mostrar_subventana)

        self.setCentralWidget(boton)

    def mostrar_subventana(self):
        # ❌ FORMA INCORRECTA:
        # La variable 'subventana' es local a este método.
        # Será destruida al finalizar la función, cerrando la ventana.
        # subventana = Subventana()
        # subventana.show()

        # ✅ FORMA CORRECTA:
        # Creamos la instancia como un atributo de la clase ('self').
        # Esto la mantiene en memoria y visible.
        self.subventana = Subventana()
        self.subventana.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())