import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QPushButton,
                               QVBoxLayout, QWidget, QLabel)


# Función auxiliar para obtener rutas absolutas
def abs_path(relative_path):
    base_path = os.path.dirname(__file__)
    return os.path.join(base_path, relative_path)


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cargando Ficheros QSS")

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Esta ventana está estilizada con un fichero .qss externo."))
        layout.addWidget(QPushButton("Botón Naranja"))

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

        # Llamamos al método para cargar el estilo
        self.cargar_qss("qss/ubuntu_style.qss")

    def cargar_qss(self, ruta_relativa):
        ruta_absoluta = abs_path(ruta_relativa)
        print(f"Cargando estilos desde: {ruta_absoluta}")
        try:
            with open(ruta_absoluta, "r") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print(f"Error abriendo la hoja de estilos: {ruta_absoluta}\n{e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())