import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QFormLayout, QLineEdit, QSpinBox
from PySide6.QtCore import Qt

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("Layout de Formulario (QFormLayout)")

# Se sigue el patrón del widget contenedor
widget_contenedor = QWidget()
window.setCentralWidget(widget_contenedor)

# 1. Crear la instancia de QFormLayout
formulario = QFormLayout()
widget_contenedor.setLayout(formulario)

# 2. Configurar la alineación
# Alinea las etiquetas a la derecha
formulario.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
# Centra todo el formulario verticalmente en la ventana
formulario.setFormAlignment(Qt.AlignmentFlag.AlignVCenter)

# 3. Añadir filas con el método addRow()
formulario.addRow("Nombre:", QLineEdit())
formulario.addRow("Apellido con texto más largo:", QLineEdit())
formulario.addRow("Edad:", QSpinBox())

window.show()
sys.exit(app.exec())