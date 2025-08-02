import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                               QPushButton, QVBoxLayout, QPlainTextEdit)


# ----------------------------------------------------
# Clase para el Editor de Estilos en Vivo
# ----------------------------------------------------
class EditorQSS(QWidget):
    def __init__(self, parent):
        super().__init__()
        # Guardamos una referencia a la ventana principal (parent)
        self.parent = parent

        self.setWindowTitle("Editor QSS en Vivo")
        self.setGeometry(100, 100, 400, 300)

        # Usamos QPlainTextEdit como un editor de texto multilínea
        self.editor = QPlainTextEdit()
        self.editor.setPlaceholderText("Escribe tu código QSS aquí...")

        # Conectamos la señal de cambio de texto al método de actualización
        self.editor.textChanged.connect(self.actualizar_estilos)

        layout = QVBoxLayout()
        layout.addWidget(self.editor)
        self.setLayout(layout)

    def actualizar_estilos(self):
        # Obtenemos el texto actual del editor
        qss = self.editor.toPlainText()
        try:
            # Aplicamos los estilos a la ventana principal
            self.parent.setStyleSheet(qss)
        except Exception as e:
            # Si hay un error de sintaxis en el QSS, simplemente lo ignoramos
            print(f"Error en QSS: {e}")


# ----------------------------------------------------
# Ventana Principal de la Aplicación
# ----------------------------------------------------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aplicación Principal")

        # Lanzar el editor en vivo
        # Le pasamos 'self' para que el editor sepa a quién aplicar los estilos
        self.editor_qss = EditorQSS(parent=self)
        self.editor_qss.show()

        # Widgets de ejemplo en la ventana principal
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Esta es una etiqueta normal."))

        label_especial = QLabel("Esta es la etiqueta del Título Principal.")
        label_especial.setObjectName("titulo_principal")  #
        layout.addWidget(label_especial)

        layout.addWidget(QPushButton("Un Botón"))

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())