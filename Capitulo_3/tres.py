import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QCheckBox
from PySide6.QtCore import Qt

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo de QCheckBox")

        # 1. Casilla de verificación normal
        self.casilla = QCheckBox("Opción 1: Acepto los términos")
        self.casilla.stateChanged.connect(self.estado_cambiado)

        # 2. Casilla de tres estados
        self.casilla_tristate = QCheckBox("Opción 2: Selección de componentes")
        self.casilla_tristate.setTristate(True) # Habilitamos el modo tristate
        self.casilla_tristate.setCheckState(Qt.PartiallyChecked) # La establecemos en estado parcial
        self.casilla_tristate.stateChanged.connect(self.estado_cambiado_tristate)

        # 3. Casilla desactivada
        self.casilla_desactivada = QCheckBox("Opción 3: No disponible")
        self.casilla_desactivada.setChecked(True)
        self.casilla_desactivada.setEnabled(False) # # Layout para organizar los widgets
        layout = QVBoxLayout()
        layout.addWidget(self.casilla)
        layout.addWidget(self.casilla_tristate)
        layout.addWidget(self.casilla_desactivada)

        widget_central = QWidget()
        widget_central.setLayout(layout)
        self.setCentralWidget(widget_central)

    def estado_cambiado(self, estado):
        # Usamos las flags para una comprobación más clara [cite: 12]
        if estado == Qt.CheckState.Checked.value:
            print("Casilla 1: Marcada") # [cite: 12]
        else: # Qt.CheckState.Unchecked.value
            print("Casilla 1: Desmarcada") # [cite: 13]

    def estado_cambiado_tristate(self, estado):
        if estado == Qt.CheckState.Checked.value:
            print("Casilla 2: Completamente Marcada")
        elif estado == Qt.CheckState.Unchecked.value:
            print("Casilla 2: Desmarcada")
        else: # Qt.CheckState.PartiallyChecked.value
            print("Casilla 2: Parcialmente Marcada (Tristate)") # # --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())