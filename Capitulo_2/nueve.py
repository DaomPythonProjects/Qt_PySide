import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Botón tipo Interruptor")
        self.boton = QPushButton("Interruptor (OFF)")

        # 1. Hacemos que el botón sea "checkable"
        self.boton.setCheckable(True)

        self.setCentralWidget(self.boton)

        # 2. Conectamos la señal clicked a un slot que acepta un argumento
        self.boton.clicked.connect(self.boton_alternado)

    def boton_alternado(self, activado):
        # El argumento 'activado' es el valor booleano enviado por la señal
        print(f"Nuevo estado del interruptor: {activado}")

        # Actualizamos el texto del botón para reflejar su estado
        if activado:
            self.boton.setText("Interruptor (ON)")
        else:
            self.boton.setText("Interruptor (OFF)")


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())