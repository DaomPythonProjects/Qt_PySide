import sys
import os
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PySide6.QtGui import QIcon, QAction
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QToolBar


# Función para obtener rutas absolutas a recursos
def abs_path(relative_path):
    base_path = os.path.dirname(__file__)
    return os.path.join(base_path, relative_path)


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo con QToolBar")
        self.resize(500, 300)

        # Crear la acción de información como atributo de clase para reutilizarla
        self.accion_info = QAction(QIcon(abs_path("info.png")), "Información", self)
        self.accion_info.triggered.connect(self.mostrar_info)

        # Llamamos al método que construye la barra de herramientas
        self._crear_barra_herramientas()

    def _crear_barra_herramientas(self):
        """Crea y configura la barra de herramientas."""
        # 1. Crear la instancia de QToolBar
        barra = QToolBar("Barra de Herramientas Principal")

        # 2. Reutilizar la acción de información existente
        barra.addAction(self.accion_info)

        barra.addSeparator()  # Añade una línea separadora

        # 3. Añadir una acción de salida sobre la marcha
        accion_salir = QAction(QIcon(abs_path("exit.png")), "Salir", self)
        accion_salir.triggered.connect(self.close)
        barra.addAction(accion_salir)

        # 4. Añadir la barra a la ventana principal
        self.addToolBar(barra)

    def mostrar_info(self):
        QMessageBox.information(self, "Información", "Esta es una acción reutilizada.")


if __name__ == "__main__":
    # Asegúrate de tener los iconos info.png y exit.png en el mismo directorio
    app = QApplication(sys.argv)
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())