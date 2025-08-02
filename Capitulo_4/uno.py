import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout
from PySide6.QtGui import QPalette, QColor

# Widget personalizado para visualizar el espacio class ColorWidget(QWidget):
"""Un widget simple que se pinta de un color para visualizar el espacio."""

# ColorWidget debe estar definido aquí
class ColorWidget(QWidget):
    def __init__(self, color):
        super().__init__()
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(color))
        self.setPalette(palette)

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo de Layouts Básicos")
        self.resize(400, 300)

        # Layout principal vertical
        layout_principal = QVBoxLayout()

        # Layout secundario horizontal
        layout_horizontal = QHBoxLayout()

        # Añadimos widgets de colores al layout horizontal
        layout_horizontal.addWidget(ColorWidget('red'))
        layout_horizontal.addWidget(ColorWidget('green'))
        layout_horizontal.addWidget(ColorWidget('blue'))

        # Añadimos el layout horizontal al layout principal
        layout_principal.addLayout(layout_horizontal)

        # Añadimos un widget directamente al layout principal
        layout_principal.addWidget(ColorWidget('yellow'))

        # Asignamos el layout principal a un widget contenedor
        widget_central = QWidget()
        widget_central.setLayout(layout_principal)
        self.setCentralWidget(widget_central)


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())