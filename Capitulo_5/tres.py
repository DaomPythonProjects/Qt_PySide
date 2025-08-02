import sys
import os
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import Qt


# Función para obtener rutas absolutas a recursos
def abs_path(relative_path):
    base_path = os.path.dirname(__file__)
    return os.path.join(base_path, relative_path)


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplos de QMessageBox")

        # 1. Establecer el icono de la aplicación
        self.setWindowIcon(QIcon(abs_path("icono.jpg")))  # Asegúrate de tener un archivo 'icono.png'

        layout = QVBoxLayout()

        # Botones para cada tipo de diálogo
        btn_info = QPushButton("Información")
        btn_info.clicked.connect(self.mostrar_info)

        btn_pregunta = QPushButton("Pregunta")
        btn_pregunta.clicked.connect(self.mostrar_pregunta)

        btn_critico = QPushButton("Crítico")
        btn_critico.clicked.connect(self.mostrar_critico)

        btn_aviso = QPushButton("Aviso Personalizado")
        btn_aviso.clicked.connect(self.mostrar_aviso)

        btn_acerca = QPushButton("Acerca de")
        btn_acerca.clicked.connect(self.mostrar_acerca)

        layout.addWidget(btn_info)
        layout.addWidget(btn_pregunta)
        layout.addWidget(btn_critico)
        layout.addWidget(btn_aviso)
        layout.addWidget(btn_acerca)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

    def mostrar_info(self):
        QMessageBox.information(self, "Información", "Esto es un mensaje informativo.")

    def mostrar_pregunta(self):
        respuesta = QMessageBox.question(self, "Pregunta", "¿Te gusta PySide6?")
        if respuesta == QMessageBox.StandardButton.Yes:
            print("Respuesta: SÍ")
        else:
            print("Respuesta: NO")

    def mostrar_critico(self):
        QMessageBox.critical(self, "Error Crítico", "Ha ocurrido un error irrecuperable.")

    def mostrar_aviso(self):
        botones = QMessageBox.StandardButton.Apply | QMessageBox.StandardButton.Cancel
        respuesta = QMessageBox.warning(self, "Aviso", "¿Seguro que deseas aplicar los cambios?", buttons=botones)
        if respuesta == QMessageBox.StandardButton.Apply:
            print("El usuario ha decidido APLICAR los cambios.")

    def mostrar_acerca(self):
        QMessageBox.about(self, "Acerca de Mi App", "Esta es una aplicación de ejemplo creada con PySide6.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())