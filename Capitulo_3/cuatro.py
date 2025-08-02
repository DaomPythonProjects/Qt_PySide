import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QRadioButton, QVBoxLayout, QGroupBox, QLabel


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Grupo de Botones Radiales")

        # Usamos un QGroupBox para agrupar visualmente nuestras opciones
        self.options_groupbox = QGroupBox("Elige una dificultad:")

        # Creamos los botones radiales
        self.radio_button_1 = QRadioButton("Fácil")
        self.radio_button_2 = QRadioButton("Normal")
        self.radio_button_3 = QRadioButton("Difícil")

        # Etiqueta para mostrar la selección actual
        self.result_label = QLabel("Selección actual: Normal")

        # Marcamos una opción por defecto
        self.radio_button_2.setChecked(True)


        # Conectamos la señal de CADA botón a un MISMO slot
        self.radio_button_1.toggled.connect(self.update_selection)
        self.radio_button_2.toggled.connect(self.update_selection)
        self.radio_button_3.toggled.connect(self.update_selection)

        # Creamos un layout vertical para el QGroupBox
        group_layout = QVBoxLayout()
        group_layout.addWidget(self.radio_button_1)
        group_layout.addWidget(self.radio_button_2)
        group_layout.addWidget(self.radio_button_3)
        self.options_groupbox.setLayout(group_layout)

        # Layout principal para la ventana
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.options_groupbox)
        main_layout.addWidget(self.result_label)

        # Contenedor central y asignación del layout
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def update_selection(self):
        # Este slot se activa por cualquier botón del grupo
        # Primero, obtenemos el botón que emitió la señal
        radio_button = self.sender()

        # Comprobamos si el botón que emitió la señal está ahora activado
        if radio_button.isChecked():  #
            self.result_label.setText(f"Selección actual: {radio_button.text()}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())