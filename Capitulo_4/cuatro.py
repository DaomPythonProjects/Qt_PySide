import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout
from PySide6.QtGui import QPalette, QColor


# Reutilizamos el widget de color para una fácil visualización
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
        self.setWindowTitle("Ejemplo de Layouts Anidados")
        self.resize(500, 300)

        # 1. Creamos el layout horizontal principal
        layout_horizontal = QHBoxLayout()  # [cite: 48]

        # 2. Creamos los dos layouts verticales que irán dentro
        layout_vertical_1 = QVBoxLayout()  # [cite: 48]
        layout_vertical_2 = QVBoxLayout()  # [cite: 48]

        # 3. Añadimos la primera "columna" al layout horizontal
        #    Es un único widget.
        layout_horizontal.addWidget(
            ColorWidget('green'))  # # 4. Añadimos los layouts verticales como la segunda y tercera columna
        #    Usamos .addLayout() para anidar un layout dentro de otro.
        layout_horizontal.addLayout(layout_vertical_1)  # layout_horizontal.addLayout(layout_vertical_2) #

        # 5. Poblamos el primer layout vertical (segunda columna)
        layout_vertical_1.addWidget(ColorWidget('blue'))  # [cite: 52]
        layout_vertical_1.addWidget(ColorWidget('red'))  # [cite: 52]

        # 6. Poblamos el segundo layout vertical (tercera columna)
        layout_vertical_2.addWidget(ColorWidget('orange'))  # [cite: 53]
        layout_vertical_2.addWidget(ColorWidget('magenta'))  # [cite: 53]
        layout_vertical_2.addWidget(ColorWidget('purple'))  # [cite: 53]

        # Asignamos el layout principal a un widget contenedor
        widget_central = QWidget()
        widget_central.setLayout(layout_horizontal)
        self.setCentralWidget(widget_central)


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())