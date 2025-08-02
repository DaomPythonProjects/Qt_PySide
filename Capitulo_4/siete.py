import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QStackedLayout
from PySide6.QtGui import QPalette, QColor
from PySide6.QtCore import Qt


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
        self.setWindowTitle("Ejemplo de QStackedLayout")
        self.resize(400, 300)

        # Creamos el layout apilado y lo hacemos un atributo de la clase
        self.stacked_layout = QStackedLayout()  #

        # Añadimos los widgets de colores al layout
        self.stacked_layout.addWidget(ColorWidget('orange'))  #
        self.stacked_layout.addWidget(ColorWidget('blue'))
        self.stacked_layout.addWidget(ColorWidget('green'))
        self.stacked_layout.addWidget(ColorWidget('red'))

        # Asignamos el layout principal a un widget contenedor
        widget_central = QWidget()
        widget_central.setLayout(self.stacked_layout)
        self.setCentralWidget(widget_central)

    # Sobrescribimos el método para capturar eventos de teclado
    def keyPressEvent(self, event):
        indice_actual = self.stacked_layout.currentIndex()  #
        total_widgets = self.stacked_layout.count()  #

        if event.key() == Qt. Key_Right:  #
            # Si presionamos la flecha derecha, avanzamos
            nuevo_indice = indice_actual + 1  #
            # Si llegamos al final, volvemos al principio
            if nuevo_indice >= total_widgets:  #
                nuevo_indice = 0  #
            self.stacked_layout.setCurrentIndex(nuevo_indice)  #

        elif event.key() == Qt.Key_Left:  #
            # Si presionamos la flecha izquierda, retrocedemos
            nuevo_indice = indice_actual - 1  #
            # Si llegamos al principio, vamos al final
            if nuevo_indice < 0:  #
                nuevo_indice = total_widgets - 1  #
            self.stacked_layout.setCurrentIndex(nuevo_indice)  #

        event.accept()  #


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())