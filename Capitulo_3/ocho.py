import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QDoubleSpinBox, QVBoxLayout, QWidget, QLabel
from PySide6.QtCore import Qt

# (La función valor_cambiado se puede reutilizar)

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("Ejemplo de QDoubleSpinBox")

layout = QVBoxLayout()
widget_central = QWidget()
widget_central.setLayout(layout)
window.setCentralWidget(widget_central)

# Creación del QDoubleSpinBox
double_spin_box = QDoubleSpinBox() # # Configuración con valores decimales
double_spin_box.setRange(0.0, 10.0)
double_spin_box.setSingleStep(0.25) #  El paso puede ser decimal
double_spin_box.setSuffix(" m")
double_spin_box.setValue(5.5)

layout.addWidget(QLabel("Campo para decimales (QDoubleSpinBox):"))
layout.addWidget(double_spin_box)
layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)

window.show()
sys.exit(app.exec())