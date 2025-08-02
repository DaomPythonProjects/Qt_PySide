import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLabel

# Creamos nuestra propia ventana heredando de QWidget
class VentanaInteractiva(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Aplicación Interactiva")

        # Crear los widgets
        self.etiqueta = QLabel("¡Aún no has hecho clic!")
        self.boton = QPushButton("¡Haz clic aquí!")

        # Conectar la señal 'clicked' del botón a nuestro slot 'self.al_hacer_clic'
        self.boton.clicked.connect(self.al_hacer_clic)

        # Crear un layout para organizar los widgets verticalmente
        layout = QVBoxLayout()
        layout.addWidget(self.etiqueta)
        layout.addWidget(self.boton)

        # Establecer el layout en la ventana
        self.setLayout(layout)

    # Este es nuestro SLOT personalizado
    def al_hacer_clic(self):
        """Este método se ejecuta cuando se presiona el botón."""
        self.etiqueta.setText("¡Genial, has interactuado conmigo!")  # Manipulamos la etiqueta con su método setText()


# --- Estructura principal de la aplicación ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaInteractiva()
    ventana.show()
    sys.exit(app.exec())