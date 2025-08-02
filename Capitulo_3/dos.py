import sys
import os # Necesario para construir rutas de forma robusta
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

# --- Función recomendada para manejar rutas de recursos ---
def abs_path(ruta_relativa):
    # Obtiene la ruta absoluta al directorio del script actual
    directorio_base = os.path.dirname(__file__)
    # Une la ruta base con la ruta relativa del recurso
    return os.path.join(directorio_base, ruta_relativa)

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("QLabel con Imagen")
window.resize(800, 600)

etiqueta_imagen = QLabel()
etiqueta_imagen.setAlignment(Qt.AlignmentFlag.AlignCenter)

# Creamos el QPixmap usando la ruta absoluta
ruta_imagen = abs_path("payaso.jpg") # Asegúrate de tener una imagen con este nombre
pixmap = QPixmap(ruta_imagen)
etiqueta_imagen.setPixmap(pixmap)

# Habilitamos el escalado del contenido
etiqueta_imagen.setScaledContents(True) #

window.setCentralWidget(etiqueta_imagen)
window.show()
sys.exit(app.exec())