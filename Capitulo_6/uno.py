import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QLabel, QToolBar, QStatusBar, QDockWidget)
from PySide6.QtGui import QAction, QIcon
from PySide6.QtCore import Qt


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ventana Principal Personalizada")
        self.resize(800, 600)

        # --- 1. Crear una acción reutilizable ---
        accion_nueva = QAction(
            QIcon.fromTheme("document-new", QIcon(":/qt-project.org/styles/commonstyle/images/new-16.png")),
            "&Nuevo",  # El '&' crea un atajo Alt+N
            self
        )
        accion_nueva.setShortcut("Ctrl+N")
        accion_nueva.setStatusTip("Crear un nuevo archivo")  # Mensaje para la barra de estado
        accion_nueva.triggered.connect(self.imprimir_mensaje)

        # --- 2. Crear la Barra de Menú ---
        menu = self.menuBar()
        menu_archivo = menu.addMenu("&Archivo")
        menu_archivo.addAction(accion_nueva)

        # --- 3. Crear la Barra de Herramientas ---
        barra_herramientas = QToolBar("Barra Principal")
        self.addToolBar(barra_herramientas)
        barra_herramientas.addAction(accion_nueva)

        # --- 4. Activar la Barra de Estado ---
        self.setStatusBar(QStatusBar(self))

        # --- 5. Crear un Panel Flotante (Dock) ---
        panel_flotante = QDockWidget("Panel de Opciones", self)
        panel_flotante.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)

        # Widget para el contenido del panel
        etiqueta_panel = QLabel("Este es un panel que puedes mover y flotar.")
        etiqueta_panel.setWordWrap(True)
        panel_flotante.setWidget(etiqueta_panel)

        self.addDockWidget(Qt.LeftDockWidgetArea, panel_flotante)

        # --- Widget Central (opcional pero común) ---
        etiqueta_central = QLabel("Contenido Principal de la Aplicación")
        etiqueta_central.setAlignment(Qt.AlignCenter)
        self.setCentralWidget(etiqueta_central)

    def imprimir_mensaje(self):
        # La barra de estado puede mostrar mensajes temporales
        self.statusBar().showMessage("Acción 'Nuevo' ejecutada.", 2000)  # Muestra por 2 segundos
        print("Acción 'Nuevo' ejecutada.")


# --- Bloque de ejecución ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())