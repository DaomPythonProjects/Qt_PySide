import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QDockWidget, QLabel, QToolBar)
from PySide6.QtGui import QPalette, QColor
from PySide6.QtCore import Qt, QSize


# Widget de color para visualizar el contenido de los docks [cite: 159]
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
        self.setWindowTitle("Ejemplo con QDockWidgets")
        self.resize(800, 600)

        # Widget central para que los docks tengan un espacio de referencia [cite: 166]
        self.setCentralWidget(ColorWidget('gray'))

        # --- Crear Dock 1 (Izquierda) ---
        dock1 = QDockWidget("Dock 1 (Móvil)", self)  #
        dock1.setWidget(ColorWidget('green'))  #
        self.addDockWidget(Qt.LeftDockWidgetArea, dock1)  #

        # --- Crear Dock 2 (Derecha, con features personalizadas) ---
        dock2 = QDockWidget("Dock 2 (Fijo)", self)  #
        dock2.setWidget(ColorWidget('yellow'))  #
        self.addDockWidget(Qt.RightDockWidgetArea, dock2)  #

        # Desactivamos todo y solo permitimos que se pueda cerrar y flotar
        dock2.setFeatures(QDockWidget.DockWidgetClosable | QDockWidget.DockWidgetFloatable)  #

        # --- Crear Dock 3 (Abajo, con tamaño mínimo) ---
        dock3 = QDockWidget("Dock 3 (Abajo)", self)  #
        dock3.setWidget(ColorWidget('blue'))  #
        dock3.setMinimumSize(QSize(200, 150))  #
        self.addDockWidget(Qt.BottomDockWidgetArea, dock3)  #


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())