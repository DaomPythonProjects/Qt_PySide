import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget,
                               QVBoxLayout, QListWidget, QPushButton, QLabel)
from PySide6.QtCore import Qt


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo de QListWidget")

        # Widget central y layout
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        layout = QVBoxLayout(widget_central)

        # Etiqueta para mostrar el estado
        self.etiqueta_estado = QLabel("Selecciona una opción de la lista.")
        self.etiqueta_estado.setAlignment(Qt.AlignCenter)

        # Creación del QListWidget
        self.lista = QListWidget()  #

        # Añadir elementos a la lista
        opciones = ["Opción 1", "Opción 2", "Opción 3"]  #
        self.lista.addItems(opciones)  #

        # Conectar la señal de cambio de ítem
        self.lista.currentItemChanged.connect(self.item_cambiado)  #

        # Botón para consultar la selección actual
        self.boton_consultar = QPushButton("¿Cuál es la selección actual?")
        self.boton_consultar.clicked.connect(self.consultar_item)

        # Añadir widgets al layout
        layout.addWidget(self.etiqueta_estado)
        layout.addWidget(self.lista)
        layout.addWidget(self.boton_consultar)

    def item_cambiado(self, item_actual, item_previo):
        """Este slot se activa cuando la selección cambia."""
        if item_actual:
            texto_item = item_actual.text()  #
            self.etiqueta_estado.setText(f"Señal recibida: '{texto_item}'")

    def consultar_item(self):
        """Este slot se activa al presionar el botón."""
        item_seleccionado = self.lista.currentItem()  #
        if item_seleccionado:
            texto_item = item_seleccionado.text()
            self.etiqueta_estado.setText(f"Consulta: '{texto_item}' está seleccionado.")
        else:
            self.etiqueta_estado.setText("Consulta: No hay ningún ítem seleccionado.")  #


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())