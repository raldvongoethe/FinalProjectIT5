
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QFrame, QPushButton, QLineEdit, QGridLayout, QSizePolicy, QSpacerItem
from PyQt6.QtCore import Qt
from Patient_profile import PatientProfileDialog

class DentalChartsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        with open("styles/dental_charts_style.qss", "r") as f:
            self.setStyleSheet(f.read())
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 24, 40, 24)
        main_layout.setSpacing(18)
        # Title and subtitle
        title = QLabel("Dental Charts")
        title.setObjectName("chartsTitle")
        main_layout.addWidget(title)
        subtitle = QLabel("Search and manage patient dental records and treatment history")
        subtitle.setObjectName("chartsSubtitle")
        main_layout.addWidget(subtitle)
        # Search bar
        search_row = QHBoxLayout()
        # Use a fixed-size container for the icon to prevent overlap
        icon_container = QFrame()
        icon_container.setFixedSize(36, 36)
        icon_container.setStyleSheet("background: #f7f7fa; border-radius: 8px;")
        icon_layout = QHBoxLayout(icon_container)
        icon_layout.setContentsMargins(8, 8, 8, 8)
        icon_layout.setSpacing(0)
        search_icon = QLabel("\U0001F50D")
        search_icon.setStyleSheet("font-size: 18px; color: #789; background: transparent;")
        search_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_layout.addWidget(search_icon)
        search_row.addWidget(icon_container)
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search patients by name, email, or phone...")
        self.search_input.setFixedHeight(36)
        self.search_input.setMinimumWidth(320)
        self.search_input.setStyleSheet("font-size: 15px; background: #f7f7fa; border-radius: 8px; border: 1.5px solid #e3e3e3; padding-left: 8px; margin-left: -8px;")
        search_row.addWidget(self.search_input)
        search_row.addStretch()
        main_layout.addLayout(search_row)
        main_layout.addSpacing(10)
        # Patient cards grid
        grid = QGridLayout()
        grid.setSpacing(24)
        self.patients = [
            {"id": "0001", "name": "John Doe", "email": "john@email.com", "phone": "(555) 123-4567", "dob": "6/15/1985", "status": "Active", "last_visit": "1/15/2024", "treatment_history": [
                {"title": "Dental Cleaning", "date": "1/15/2024", "desc": "Professional cleaning and fluoride treatment", "doctor": "Dr. Gigi"},
                {"title": "Cavity - Tooth #14", "date": "12/10/2023", "desc": "Composite filling placed", "doctor": "Dr. Gigi"},
                {"title": "Routine Checkup", "date": "8/22/2023", "desc": "X-rays taken, no issues found", "doctor": "Dr. Gigi"}
            ], "notes": "Good oral hygiene. Recommend 6-month checkups and daily flossing."},
            {"id": "0002", "name": "Jane Smith", "email": "jane@email.com", "phone": "(555) 234-5678", "dob": "7/20/1987", "status": "Active", "last_visit": "1/10/2024", "treatment_history": [
                {"title": "Root Canal", "date": "1/10/2024", "desc": "Root canal treatment performed", "doctor": "Dr. Gigi"}
            ], "notes": "Sensitive teeth. Prefers afternoon appointments."},
            {"id": "0003", "name": "Mike Johnson", "email": "mike@email.com", "phone": "(555) 345-6789", "dob": "3/2/1990", "status": "Active", "last_visit": "1/8/2024", "treatment_history": [
                {"title": "Extraction", "date": "1/8/2024", "desc": "Wisdom tooth extraction", "doctor": "Dr. Gigi"}
            ], "notes": "Nervous patient. Needs extra reassurance."},
            {"id": "0004", "name": "Sarah Wilson", "email": "sarah@email.com", "phone": "(555) 456-7890", "dob": "11/5/1992", "status": "Inactive", "last_visit": "12/1/2023", "treatment_history": [
                {"title": "Routine Checkup", "date": "12/1/2023", "desc": "Routine dental checkup", "doctor": "Dr. Gigi"}
            ], "notes": "Missed last appointment."}
        ]
        for i, patient in enumerate(self.patients):
            card = QFrame()
            card.setObjectName("patientCard")
            card.setMinimumWidth(340)
            card.setMaximumWidth(400)
            card.setStyleSheet("")  # Use QSS only
            card_layout = QVBoxLayout(card)
            card_layout.setSpacing(8)
            # Top row: avatar, name, status
            top_row = QHBoxLayout()
            avatar = QLabel("\U0001F464")
            avatar.setStyleSheet("background: #90caf9; color: #fff; border-radius: 32px; font-size: 36px; min-width: 56px; min-height: 56px; max-width: 56px; max-height: 56px; text-align: center;")
            avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
            top_row.addWidget(avatar)
            name_col = QVBoxLayout()
            name_lbl = QLabel(f"<b>{patient['name']}</b>")
            name_lbl.setStyleSheet("font-size: 18px;")
            name_col.addWidget(name_lbl)
            id_lbl = QLabel(f"ID: {patient['id']}")
            id_lbl.setStyleSheet("font-size: 14px; color: #888;")
            name_col.addWidget(id_lbl)
            top_row.addLayout(name_col)
            top_row.addStretch()
            status_lbl = QLabel(patient['status'])
            if patient['status'] == 'Active':
                status_lbl.setObjectName("statusActive")
            else:
                status_lbl.setObjectName("statusInactive")
            top_row.addWidget(status_lbl)
            card_layout.addLayout(top_row)
            # Info row: email, phone, last visit
            info_row = QVBoxLayout()
            email_lbl = QLabel(f"\u2709\ufe0f  {patient['email']}")
            email_lbl.setStyleSheet("font-size: 15px; color: #444;")
            info_row.addWidget(email_lbl)
            phone_lbl = QLabel(f"\U0001F4DE  {patient['phone']}")
            phone_lbl.setStyleSheet("font-size: 15px; color: #444;")
            info_row.addWidget(phone_lbl)
            visit_lbl = QLabel(f"\U0001F4C5  Last visit: {patient['last_visit']}")
            visit_lbl.setStyleSheet("font-size: 15px; color: #444;")
            info_row.addWidget(visit_lbl)
            card_layout.addLayout(info_row)
            # View Profile button
            btn_row = QHBoxLayout()
            btn_row.addStretch()
            view_btn = QPushButton("View Full Profile")
            view_btn.setObjectName("viewProfileBtn")
            view_btn.setMinimumWidth(220)
            view_btn.setMaximumWidth(300)
            view_btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            view_btn.setStyleSheet("")  # Use QSS only
            view_btn.clicked.connect(lambda checked, p=patient: self.open_profile(p))
            btn_row.addWidget(view_btn, alignment=Qt.AlignmentFlag.AlignHCenter)
            btn_row.addStretch()
            card_layout.addLayout(btn_row)
            grid.addWidget(card, i // 3, i % 3)
        main_layout.addLayout(grid)
        main_layout.addStretch()
    def open_profile(self, patient):
        dlg = PatientProfileDialog(patient, self)
        dlg.exec()
