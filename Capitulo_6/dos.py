import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStatusBar, QMessageBox
from PySide6.QtGui import QAction, QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("App con Menús y Acciones")
        self.setWindowIcon(QIcon("icono.png"))  # Asume que tienes un icono.png

        # Es una buena práctica crear la barra de estado una sola vez
        self.setStatusBar(QStatusBar(self))

        # Llamamos al método que construye toda la estructura del menú
        self._create_menus()

    def _create_menus(self):
        """Método privado para encapsular la creación de menús."""
        # 1. Obtener la barra de menús
        menu_bar = self.menuBar()

        # 2. Menú de Archivo
        menu_archivo = menu_bar.addMenu("&Archivo")

        # --- Acción de Salir (creada explícitamente) ---
        accion_salir = QAction(QIcon("exit.png"), "&Salir", self)
        accion_salir.setShortcut("Ctrl+Q")
        accion_salir.setStatusTip("Cierra la aplicación")
        accion_salir.triggered.connect(self.close)

        menu_archivo.addSeparator()
        menu_archivo.addAction(accion_salir)

        # 3. Menú de Ayuda
        menu_ayuda = menu_bar.addMenu("A&yuda")

        # --- Acción de Información (creada explícitamente) ---
        accion_info = QAction(QIcon("info.png"), "&Información",self)
        accion_info.setShortcut("Ctrl+I")
        accion_info.setStatusTip("Muestra información sobre la aplicación")
        accion_info.triggered.connect(self.mostrar_info)

        menu_ayuda.addAction(accion_info)

    def mostrar_info(self):
        """Slot para mostrar un diálogo de información."""
        QMessageBox.information(
            self,
            "Información",
            "Esta es una aplicación de demostración de menús."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())