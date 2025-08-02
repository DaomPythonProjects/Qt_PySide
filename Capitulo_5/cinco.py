import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QLabel, QFileDialog, QInputDialog,
    QFontDialog, QColorDialog
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    """
    Ventana principal que contiene botones para lanzar cada tipo de diálogo específico.
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Demostración de Diálogos Específicos")
        self.setMinimumSize(400, 500)

        # Layout y widget contenedor principal
        layout = QVBoxLayout()
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        # ----- Botones para cada diálogo -----
        btn_open_file = QPushButton("📂 Abrir Archivo (QFileDialog)")
        btn_open_file.clicked.connect(self.open_file_dialog)

        btn_get_text = QPushButton("✍️ Introducir Texto (QInputDialog)")
        btn_get_text.clicked.connect(self.get_text_dialog)

        btn_get_item = QPushButton("📋 Seleccionar Opción (QInputDialog)")
        btn_get_item.clicked.connect(self.get_item_dialog)

        btn_get_font = QPushButton("✒️ Elegir Fuente (QFontDialog)")
        btn_get_font.clicked.connect(self.get_font_dialog)

        btn_get_color = QPushButton("🎨 Elegir Color (QColorDialog)")
        btn_get_color.clicked.connect(self.get_color_dialog)

        # ----- Etiqueta de destino para cambios visuales -----
        self.target_label = QLabel("Texto de ejemplo para aplicar estilos")
        self.target_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.target_label.setStyleSheet("padding: 10px; border: 1px solid #ccc; border-radius: 5px;")

        # ----- Añadir widgets al layout -----
        layout.addWidget(btn_open_file)
        layout.addWidget(btn_get_text)
        layout.addWidget(btn_get_item)
        layout.addWidget(btn_get_font)
        layout.addWidget(btn_get_color)
        layout.addStretch()  # Añade un espacio elástico
        layout.addWidget(self.target_label)

    # ----- Slots (Métodos) para cada botón -----

    def open_file_dialog(self):
        filepath, _ = QFileDialog.getOpenFileName(self, "Abrir un archivo")
        if filepath:
            print(f"Archivo seleccionado: {filepath}")
            self.target_label.setText(f"Abierto: {filepath.split('/')[-1]}")

    def get_text_dialog(self):
        text, ok = QInputDialog.getText(self, "Entrada de Texto", "Introduce tu nombre:")
        if ok and text:
            print(f"Texto introducido: {text}")
            self.target_label.setText(f"¡Hola, {text}!")

    def get_item_dialog(self):
        items = ["Python", "JavaScript", "C++", "Java"]
        item, ok = QInputDialog.getItem(self, "Seleccionar Lenguaje", "Elige tu lenguaje favorito:", items,
                                        editable=False)
        if ok and item:
            print(f"Opción seleccionada: {item}")
            self.target_label.setText(f"Lenguaje: {item}")

    def get_font_dialog(self):
        font, ok = QFontDialog.getFont(self)
        if ok:
            print(f"Fuente seleccionada: {font.family()}, Tamaño: {font.pointSize()}")
            self.target_label.setFont(font)

    def get_color_dialog(self):
        color = QColorDialog.getColor()
        if color.isValid():
            print(f"Color seleccionado (hex): {color.name()}")
            # Cambiamos el color de fondo de la etiqueta usando hojas de estilo
            self.target_label.setStyleSheet(
                f"""
                background-color: {color.name()};
                color: #000;
                padding: 10px; 
                border: 1px solid #ccc; 
                border-radius: 5px;
                """
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())