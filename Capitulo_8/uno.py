import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QWidget, QVBoxLayout

# Hoja de estilo QSS para un tema oscuro simple
QSS = """
    QWidget {
        background-color: #2E2E2E;
        color: #FFFFFF;
        font-size: 14px;
    }
    QPushButton {
        background-color: #555555;
        border: 1px solid #777777;
        padding: 5px;
        border-radius: 3px;
    }
    QPushButton:hover {
        background-color: #666666;
    }
    QPushButton:pressed {
        background-color: #444444;
    }
    QLabel {
        color: #CCCCCC;
    }
"""


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aplicación con Tema Personalizado")
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Esta aplicación usa un tema personalizado con QSS."))
        layout.addWidget(QPushButton("Botón 1"))
        layout.addWidget(QPushButton("Botón 2"))

        widget_central = QWidget()
        widget_central.setLayout(layout)
        self.setCentralWidget(widget_central)


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 1. Establecer el estilo base
    app.setStyle("Fusion")

    # 2. Aplicar la hoja de estilo personalizada
    app.setStyleSheet(QSS)

    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())