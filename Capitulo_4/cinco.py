import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QLabel

# Reutilizamos nuestro widget personalizado de la lección anterior
class Caja(QLabel):
    def __init__(self, color):
        super().__init__()
        self.setStyleSheet(f"background-color: {color}")

# ----------------------------------------------------
# Ventana Principal de la Aplicación
# ----------------------------------------------------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo con QGridLayout")
        self.setFixedSize(400, 300)

        # 1. Creamos una instancia del layout de cuadrícula
        grid_layout = QGridLayout() # [cite: 26]

        # 2. Añadimos widgets en posiciones específicas
        grid_layout.addWidget(Caja("orange"), 0, 0) #
        grid_layout.addWidget(Caja("purple"), 0, 1)
        grid_layout.addWidget(Caja("green"), 1, 0) # grid_layout.addWidget(Caja("red"), 1, 1) # # 3. Añadimos un widget que ocupa 1 fila y 2 columnas (expansión)
        grid_layout.addWidget(Caja("blue"), 2, 0, 1, 2)

        # 4. Creamos un widget contenedor y le asignamos el layout
        container = QWidget() # [cite: 27]
        container.setLayout(grid_layout) # [cite: 27]
        self.setCentralWidget(container)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())