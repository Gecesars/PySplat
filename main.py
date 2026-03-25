import sys
import qdarktheme
from PySide6.QtWidgets import QApplication
from src.gui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    
    # Apply modern dark theme
    qdarktheme.setup_theme(
        theme="dark",
        custom_colors={"primary": "#0d6efd"}
    )
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
