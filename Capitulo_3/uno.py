import sys

from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel
from PySide6.QtCore import Qt # Importamos Qt para las banderas de alineación [cite: 15]

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("Alineación de QLabel")
window.resize(400, 200)

etiqueta = QLabel("Texto Centrado")
etiqueta.setFont(QFont("Arial", 18))

# Para alinear, usamos el método setAlignment() y combinamos banderas
# con el operador | (OR a nivel de bits).
etiqueta.setAlignment(Qt.AlignmentFlag.AlignCenter) # [cite: 16]

# La línea anterior es un atajo para la combinación de centrado horizontal y vertical:
# etiqueta.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter)

window.setCentralWidget(etiqueta)
window.show()
sys.exit(app.exec())