import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QPushButton,
                               QWidget, QVBoxLayout, QMessageBox)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplos de QMessageBox")

        button_manual = QPushButton("Pregunta (Método Manual)")
        button_manual.clicked.connect(self.show_manual_question)

        button_static = QPushButton("Pregunta (Método Rápido)")
        button_static.clicked.connect(self.show_static_question)

        layout = QVBoxLayout()
        layout.addWidget(button_manual)
        layout.addWidget(button_static)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def show_manual_question(self):
        """Construye un QMessageBox paso a paso."""
        dialog = QMessageBox(self)
        dialog.setWindowTitle("Título Manual")
        dialog.setText("¿Deseas guardar los cambios?")
        dialog.setIcon(QMessageBox.Icon.Question)
        dialog.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        # Opcional: Traducir botones
        dialog.button(QMessageBox.StandardButton.Yes).setText("Aceptar")
        dialog.button(QMessageBox.StandardButton.No).setText("Cancelar")

        result = dialog.exec()

        if result == QMessageBox.StandardButton.Yes:
            print("Respuesta (Manual): SÍ")
        else:
            print("Respuesta (Manual): NO")


    def show_static_question(self):
        """Usa un método estático para lograr un resultado similar."""
        result = QMessageBox.question(self, "Título Rápido", "¿Deseas guardar los cambios?")

        if result == QMessageBox.StandardButton.Yes:
            print("Respuesta (Rápida): SÍ")
        else:
            print("Respuesta (Rápida): NO")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())