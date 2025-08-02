import sys
from qt_material import apply_stylesheet
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton

app = QApplication(sys.argv)

# Aplicar un tema de qt-material
# Hay muchos temas disponibles, puedes consultarlos en la documentación. [cite: 175]
apply_stylesheet(app, theme='dark_teal.xml') # [cite: 174, 175]

window = QMainWindow()
window.setCentralWidget(QPushButton("Botón Material"))
window.show()

sys.exit(app.exec())