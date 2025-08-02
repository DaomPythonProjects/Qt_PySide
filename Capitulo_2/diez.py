import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QLineEdit


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # El título inicial de la ventana
        self.setWindowTitle("Título Inicial")

        # 1. Creamos un QLineEdit y lo guardamos como atributo
        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText("Escribe aquí para cambiar el título...")

        # 2. Conectamos la señal textChanged al slot update_title
        self.line_edit.textChanged.connect(self.update_title)

        # 3. Lo establecemos como widget central
        self.setCentralWidget(self.line_edit)

    def update_title(self, new_text):
        """
        Este slot se activa cada vez que el texto en QLineEdit cambia.
        Recibe el nuevo texto como argumento.
        """
        # 4. Recuperamos el texto y actualizamos el título de la ventana
        print(f"Texto recuperado: {new_text}")
        self.setWindowTitle(new_text)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())