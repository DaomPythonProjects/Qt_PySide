import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget,
                               QTabWidget, QLabel)

# Reutilizamos nuestro widget personalizado de lecciones anteriores
class Caja(QLabel):
    """Un widget simple para visualizar un recuadro de color."""

    def __init__(self, color: str):
        super().__init__()
        self.setStyleSheet(f"background-color: {color}")

# ----------------------------------------------------
# Ventana Principal de la Aplicación
# ----------------------------------------------------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo con QTabWidget")
        self.setFixedSize(400, 300)

        # 1. Crear una instancia de QTabWidget
        tabs = QTabWidget()

        # 2. Personalizar el QTabWidget
        tabs.setTabPosition(QTabWidget.TabPosition.West)
        tabs.setMovable(True)

        # 3. Añadir pestañas con el método addTab()
        tabs.addTab(Caja("orange"), "Naranja")
        tabs.addTab(Caja("purple"), "Púrpura")
        tabs.addTab(Caja("green"), "Verde")
        tabs.addTab(Caja("red"), "Rojo")

        # 4. Establecer el QTabWidget como widget central
        self.setCentralWidget(tabs)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())