import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel

# 1. Crear la instancia de la aplicación
app = QApplication(sys.argv)

# 2. Crear una ventana (un QWidget básico)
window = QWidget()
window.setWindowTitle("Mi Primera App con PySide")
window.setGeometry(100, 100, 280, 80) # Posición X, Y y Tamaño Ancho, Alto

# 3. Crear una etiqueta de texto dentro de la ventana
hello_msg = QLabel("<h1>¡Hola, Mundo!</h1>", parent=window)
hello_msg.move(60, 15) # Posición dentro de la ventana

# 4. Mostrar la ventana
window.show()

# 5. Iniciar el bucle de eventos de la aplicación
sys.exit(app.exec())

