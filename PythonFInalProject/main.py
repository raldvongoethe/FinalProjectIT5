import sys
import os
from PyQt6.QtWidgets import QApplication
from login import LoginPage  # From root directory

# Ensure patient directory is accessible for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'patient'))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginPage()
    window.show()
    sys.exit(app.exec())