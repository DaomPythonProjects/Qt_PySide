import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel


# ----------------------------------------------------
# Definición de nuestro Widget Personalizado "Caja"
# ----------------------------------------------------
class Caja(QLabel):
    """
    Un widget personalizado que hereda de QLabel para mostrar
    un recuadro de un color específico.
    """

    def __init__(self, color):
        super().__init__()
        # Usamos setStyleSheet para aplicar un estilo similar a CSS
        # que establece el color de fondo.
        self.setStyleSheet(f"background-color: {color}")

    # ----------------------------------------------------


# Ventana Principal de la Aplicación
# ----------------------------------------------------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Widget Personalizado")

        # Creamos una instancia de nuestro widget personalizado 'Caja'
        # Le pasamos un color, en este caso 'green'.
        caja_verde = Caja("green")

        # Establecemos la caja como el widget central.
        # Ocupará todo el espacio disponible en la ventana.
        self.setCentralWidget(caja_verde)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())