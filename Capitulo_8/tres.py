import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel
from PySide6.QtGui import QPalette, QColor


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo con QPalette")
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Este es un texto de ejemplo."))
        layout.addWidget(QPushButton("Botón de Ejemplo"))

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 1. Establecer el estilo de la aplicación a "Fusion"
    app.setStyle("Fusion")

    # 2. Crear y configurar la paleta oscura
    paleta_oscura = QPalette()

    # Color de fondo de las ventanas
    paleta_oscura.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
    # Color del texto de las ventanas
    paleta_oscura.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
    # Color base (usado en fondos de widgets como QLineEdit)
    paleta_oscura.setColor(QPalette.ColorRole.Base, QColor(25, 25, 25))
    # Color de texto alternativo (para contraste)
    paleta_oscura.setColor(QPalette.ColorRole.AlternateBase, QColor(53, 53, 53))
    # Color de texto para tooltips
    paleta_oscura.setColor(QPalette.ColorRole.ToolTipBase, QColor(0, 0, 0))
    paleta_oscura.setColor(QPalette.ColorRole.ToolTipText, QColor(255, 255, 255))
    # Color del texto general
    paleta_oscura.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
    # Color de fondo de los botones
    paleta_oscura.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
    # Color del texto de los botones
    paleta_oscura.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
    # Color del texto brillante (para indicar deshabilitado)
    paleta_oscura.setColor(QPalette.ColorRole.BrightText, QColor(255, 0, 0))
    # Color de los elementos resaltados
    paleta_oscura.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
    # Color del texto de los elementos resaltados
    paleta_oscura.setColor(QPalette.ColorRole.HighlightedText, QColor(0, 0, 0))

    # 3. Aplicar la paleta a la aplicación
    app.setPalette(paleta_oscura)

    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())