import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("Layout Vertical (QVBoxLayout)")

# 1. Crear el layout
layout_vertical = QVBoxLayout()

# 2. Crear el widget contenedor
widget_contenedor = QWidget()
widget_contenedor.setLayout(layout_vertical) # 3. Aplicar el layout al contenedor

# 4. Asignar el contenedor como widget central
window.setCentralWidget(widget_contenedor)

# Añadimos widgets al layout y este los organiza
layout_vertical.addWidget(QLabel("Widget 1", styleSheet="background-color: #A3E4D7"))
layout_vertical.addWidget(QLabel("Widget 2", styleSheet="background-color: #D4E6F1"))
layout_vertical.addWidget(QLabel("Widget 3", styleSheet="background-color: #F5B7B1"))

window.show()
sys.exit(app.exec())