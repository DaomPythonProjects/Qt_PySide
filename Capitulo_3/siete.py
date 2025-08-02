import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLineEdit, QWidget, QVBoxLayout, QLabel


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo con QLineEdit")

        # 1. Creamos el QLineEdit y lo configuramos
        self.line_edit = QLineEdit()
        self.line_edit.setMaxLength(20)
        self.line_edit.setPlaceholderText("Escribe algo y presiona Enter...")

        # Etiqueta para mostrar los cambios en tiempo real
        self.label = QLabel("El texto aparecerá aquí en tiempo real.")

        # 2. Conectamos las señales a los slots
        self.line_edit.textChanged.connect(self.texto_cambiado)
        self.line_edit.returnPressed.connect(self.enter_presionado)

        # Layout y widget central
        layout = QVBoxLayout()
        layout.addWidget(self.line_edit)
        layout.addWidget(self.label)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def texto_cambiado(self, texto):
        """
        Este slot se activa con la señal textChanged.
        Recibe el texto actual automáticamente.
        """
        print(f"Texto cambiado: {texto}")  #
        self.label.setText(texto)

    def enter_presionado(self):
        """
        Este slot se activa con la señal returnPressed.
        """
        # Aquí recuperamos el texto manualmente desde el widget
        texto_actual = self.line_edit.text()
        print(f"Enter presionado. El texto final es: '{texto_actual}'")
        self.label.setText(f"¡Texto '{texto_actual}' confirmado!")
        self.line_edit.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())