import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QFrame, QGraphicsOpacityEffect
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from Registration import RegistrationPage
from admin_dashboard import AdminDashboard
from patient.patient_pov import PatientPOV  # Import from patient directory

class LoginPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gigi Den Care - Login")
        self.setFixedSize(400, 500)

        # Load stylesheet
        try:
            with open("styles/loginpage_style.qss", "r") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print(f"Failed to load loginpage_style.qss: {e}")

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Floating form card
        form_card = QFrame()
        form_card.setObjectName("formCard")
        form_layout = QVBoxLayout()
        form_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Logo + Title row
        row_layout = QHBoxLayout()
        row_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        logo = QLabel()
        pixmap = QPixmap("assets/logo.png")
        if not pixmap.isNull():
            pixmap = pixmap.scaled(
                90, 90,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            logo.setPixmap(pixmap)
            opacity_effect = QGraphicsOpacityEffect()
            opacity_effect.setOpacity(0.6)
            logo.setGraphicsEffect(opacity_effect)
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setObjectName("logo")

        title = QLabel("Gigi Den Care")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)

        row_layout.addWidget(logo)
        row_layout.addSpacing(10)
        row_layout.addWidget(title, alignment=Qt.AlignmentFlag.AlignVCenter)

        # Email input
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")

        # Password input
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        # Login button
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.handle_login)

        # Register link
        register_btn = QPushButton("Register")
        register_btn.setObjectName("registerBtn")
        register_btn.clicked.connect(self.handle_register)

        # Add widgets to form layout
        form_layout.addLayout(row_layout)
        form_layout.addSpacing(20)
        form_layout.addWidget(self.email_input)
        form_layout.addWidget(self.password_input)
        form_layout.addSpacing(10)
        form_layout.addWidget(login_btn)
        form_layout.addWidget(register_btn)

        form_card.setLayout(form_layout)

        # Add to main layout
        main_layout.addWidget(form_card)
        self.setLayout(main_layout)

        self.registration_window = None
        self.admin_dashboard_window = None
        self.patient_window = None

    def handle_login(self):
        email = self.email_input.text().strip()
        password = self.password_input.text().strip()

        if email == "admin@gigi.com" and password == "admin123":
            if self.admin_dashboard_window is None:
                self.admin_dashboard_window = AdminDashboard(login_window=self)
            self.admin_dashboard_window.show()
            self.hide()
        elif email == "user@gigi.com" and password == "user123":
            if self.patient_window is None:
                self.patient_window = PatientPOV()
            self.patient_window.show()
            self.hide()
        else:
            QMessageBox.warning(self, "Error", "Invalid email or password.")

    def handle_register(self):
        if self.registration_window is None:
            self.registration_window = RegistrationPage(login_window=self)
        self.registration_window.show()
        self.hide()