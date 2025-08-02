import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QComboBox

# Definimos los métodos que manejarán las señales (slots)
def indice_cambiado(indice):
    """ Este método se ejecuta cuando cambia el índice. """
    print(f"Nuevo índice seleccionado: {indice}")

def texto_cambiado(texto):
    """ Este método se ejecuta cuando cambia el texto. """
    print(f"Nuevo texto seleccionado: '{texto}'")


app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("Ejemplo de QComboBox")
window.resize(400, 100)

desplegable = QComboBox()

# Añadimos las opciones
opciones = ["", "Python", "JavaScript", "C++", "Rust"]
desplegable.addItems(opciones)

# Conectamos las señales a nuestros métodos [cite: 8, 9]
desplegable.currentIndexChanged.connect(indice_cambiado)
desplegable.currentTextChanged.connect(texto_cambiado)


window.setCentralWidget(desplegable)
window.show()

# Consultamos y mostramos el estado inicial del desplegable
print("--- Estado Inicial ---")
print(f"Índice actual: {desplegable.currentIndex()}") # print(f"Texto actual: '{desplegable.currentText()}'") #
print("--------------------")


sys.exit(app.exec())