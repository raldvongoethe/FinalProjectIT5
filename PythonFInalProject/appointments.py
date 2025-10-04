import sys
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame, QDateEdit,
    QGridLayout, QSizePolicy, QScrollArea
)
from PyQt6.QtCore import Qt, QDate, pyqtSignal
from PyQt6.QtGui import QColor
from add_appointment import AddAppointmentDialog

class AppointmentsPage(QWidget):
    date_changed = pyqtSignal(QDate)

    def __init__(self, parent=None, appointments_data=None, on_back=None):
        super().__init__(parent)
        self.setWindowTitle("Appointments")
        self.on_back = on_back
        self.appointments_data = appointments_data if appointments_data is not None else [
            {"patient": "John Doe", "phone": "(555) 123-4567", "date": "2025-09-23", "time": "09:00", "treatment": "Cleaning", "status": "confirmed"},
            {"patient": "Jane Smith", "phone": "(555) 234-5678", "date": "2025-09-23", "time": "10:30", "treatment": "Root Canal", "status": "pending"},
            {"patient": "Mike Johnson", "phone": "(555) 345-6789", "date": "2025-09-23", "time": "14:00", "treatment": "Filling", "status": "confirmed"},
            {"patient": "Sarah Wilson", "phone": "(555) 456-7890", "date": "2025-09-23", "time": "15:30", "treatment": "Extraction", "status": "confirmed"},
        ]
        self.setMinimumSize(900, 600)
        with open("styles/appointment_style.qss", "r") as f:
            self.setStyleSheet(f.read())

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(32, 24, 32, 24)
        main_layout.setSpacing(18)

        # Header row
        header_row = QHBoxLayout()
        title_col = QVBoxLayout()
        title = QLabel("Dental Appointment Management")
        title.setObjectName("title")
        subtitle = QLabel("Manage patient dental appointments and treatment schedules")
        subtitle.setStyleSheet("font-size:15px; color:#789; margin-bottom:8px; background: transparent;")
        title_col.addWidget(title)
        title_col.addWidget(subtitle)
        header_row.addLayout(title_col)
        header_row.addStretch()
        add_btn = QPushButton("+ Add Appointment")
        add_btn.setObjectName("addBtn")
        add_btn.setFixedHeight(36)
        add_btn.setFixedWidth(170)
        add_btn.setStyleSheet("padding-left: 18px; padding-right: 18px; font-size: 15px;")
        add_btn.clicked.connect(self.open_add_dialog)
        header_row.addWidget(add_btn)
        main_layout.addLayout(header_row)

        # Main content: 2 columns
        content_row = QHBoxLayout()
        content_row.setSpacing(24)

        # --- Left: Calendar and Time Slots ---
        left_card = QFrame()
        left_card.setObjectName("LeftCard")
        left_card.setMinimumWidth(380)
        left_card.setMaximumWidth(400)
        left_layout = QVBoxLayout(left_card)
        left_layout.setContentsMargins(28, 28, 28, 28)
        left_layout.setSpacing(20)

        cal_row = QHBoxLayout()
        cal_icon = QLabel("\U0001F4C5")
        cal_icon.setStyleSheet("font-size:20px; color:#1976d2;")
        cal_row.addWidget(cal_icon)
        cal_row.addWidget(QLabel("<b>Calendar</b>"))
        cal_row.addStretch()
        left_layout.addLayout(cal_row)

        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.fromString("2025-09-23", "yyyy-MM-dd"))
        self.date_edit.setDisplayFormat("dd/MM/yyyy")
        self.date_edit.setFixedHeight(40)
        self.date_edit.setMinimumWidth(260)
        self.date_edit.setMaximumWidth(280)
        self.date_edit.dateChanged.connect(self.on_date_changed)
        left_layout.addWidget(self.date_edit)

        left_layout.addSpacing(8)
        left_layout.addWidget(QLabel("<b>Available Time Slots</b>"))

        # Time slots grid with 2 columns
        self.time_slots_grid = QGridLayout()
        self.time_slots_grid.setHorizontalSpacing(20)
        self.time_slots_grid.setVerticalSpacing(15)
        self.time_slots_container = QWidget()
        self.time_slots_container.setLayout(self.time_slots_grid)
        self.time_slots_container.setMaximumWidth(360)  # Limit width to fit within card
        self.update_time_slots()
        left_layout.addWidget(self.time_slots_container)

        left_layout.addStretch()
        content_row.addWidget(left_card)

        # --- Right: Today's Appointments ---
        right_card = QFrame()
        right_card.setObjectName("RightCard")
        right_layout = QVBoxLayout(right_card)
        right_layout.setContentsMargins(24, 24, 24, 24)
        right_layout.setSpacing(12)

        right_layout.addWidget(QLabel("<b>Today's Appointments</b>"))
        self.date_label = QLabel("Tuesday, September 23, 2025")
        self.date_label.setStyleSheet("color:#789; font-size:15px; margin-bottom:8px;")
        right_layout.addWidget(self.date_label)

        # Scroll area for appointment cards
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.appt_list_widget = QWidget()
        self.appt_list_layout = QVBoxLayout(self.appt_list_widget)
        self.appt_list_layout.setSpacing(16)
        self.appt_list_layout.setContentsMargins(0, 0, 0, 0)
        self.refresh_appointments()
        self.scroll.setWidget(self.appt_list_widget)
        right_layout.addWidget(self.scroll)
        content_row.addWidget(right_card)

        main_layout.addLayout(content_row)

    def create_appointment_card(self, appt):
        card = QFrame()
        card.setStyleSheet("background:#fff; border-radius:12px; border:1.5px solid #e3e3e3;")
        card.setMinimumHeight(90)
        card.setMaximumHeight(110)
        layout = QHBoxLayout(card)
        layout.setContentsMargins(18, 12, 18, 12)
        layout.setSpacing(24)
        layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        # Avatar
        avatar = QLabel("\U0001F464")
        avatar.setStyleSheet("background:#90caf9; color:#fff; border-radius:24px; font-size:28px; min-width:40px; min-height:40px; max-width:40px; max-height:40px; text-align:center;")
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(avatar, alignment=Qt.AlignmentFlag.AlignVCenter)

        # Info
        info_col = QVBoxLayout()
        info_col.setSpacing(2)
        info_col.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        name = QLabel(f"<b>{appt.get('patient','')}</b>")
        name.setStyleSheet("font-size:15px;")
        info_col.addWidget(name)
        phone = QLabel(appt.get("phone", ""))
        phone.setStyleSheet("color:#789; font-size:13px;")
        info_col.addWidget(phone)
        time_row = QHBoxLayout()
        time_icon = QLabel("\U0001F551")
        time_icon.setStyleSheet("font-size:13px; color:#1976d2;")
        time_row.addWidget(time_icon)
        time_lbl = QLabel(appt.get("time", ""))
        time_lbl.setStyleSheet("font-size:13px;")
        time_row.addWidget(time_lbl)
        time_row.addStretch()
        info_col.addLayout(time_row)
        layout.addLayout(info_col, stretch=2)

        # Treatment & Status
        right_col = QVBoxLayout()
        right_col.setSpacing(8)
        right_col.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight)
        treat = QLabel(appt.get("treatment", ""))
        treat.setStyleSheet("background:#90caf9; color:#1976d2; border-radius:8px; padding:4px 12px; font-size:13px;")
        right_col.addWidget(treat, alignment=Qt.AlignmentFlag.AlignRight)
        status = appt.get("status", "")
        if status == "confirmed":
            status_lbl = QLabel("confirmed")
            status_lbl.setStyleSheet("background:#00d26a; color:#fff; border-radius:8px; padding:4px 12px; font-size:13px;")
        elif status == "pending":
            status_lbl = QLabel("pending")
            status_lbl.setStyleSheet("background:#fff3e0; color:#fb8c00; border:1px solid #fb8c00; border-radius:8px; padding:4px 12px; font-size:13px;")
        else:
            status_lbl = QLabel(status)
            status_lbl.setStyleSheet("background:#e0e0e0; color:#333; border-radius:8px; padding:4px 12px; font-size:13px;")
        right_col.addWidget(status_lbl, alignment=Qt.AlignmentFlag.AlignRight)
        layout.addLayout(right_col, stretch=1)

        return card

    def open_add_dialog(self):
        dialog = AddAppointmentDialog(self)
        if dialog.exec():
            new_appt = dialog.get_data()
            new_appt["phone"] = "(555) 000-0000"
            self.appointments_data.append(new_appt)
            self.refresh_appointments()

    def refresh_appointments(self):
        for i in reversed(range(self.appt_list_layout.count())):
            widget = self.appt_list_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()
        current_date = self.date_edit.date().toString("yyyy-MM-dd")
        for appt in self.appointments_data:
            if appt["date"] == current_date:
                card = self.create_appointment_card(appt)
                self.appt_list_layout.addWidget(card)
        self.appt_list_layout.addStretch()
        self.update_date_label()

    def update_time_slots(self):
        # Clear existing buttons
        for i in reversed(range(self.time_slots_grid.count())):
            widget = self.time_slots_grid.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        slots = [
            "08:00", "08:30", "09:00", "09:30", "10:00", "11:00",
            "11:30", "14:30", "15:00", "16:00", "16:30", "17:00", "17:30"
        ]
        current_date = self.date_edit.date().toString("yyyy-MM-dd")
        taken_slots = [appt["time"] for appt in self.appointments_data if appt["date"] == current_date]

        # Ensure the grid will distribute space nicely
        self.time_slots_grid.setColumnStretch(0, 1)
        self.time_slots_grid.setColumnStretch(1, 1)

        # Create buttons without per-widget big style overrides.
        for index, slot in enumerate(slots):
            row = index // 2
            col = index % 2

            btn = QPushButton(slot)
            btn.setObjectName("TimeSlotBtn")

            # Prefer min width and allow expansion rather than hard-fixed width
            btn.setMinimumWidth(120)
            btn.setMaximumWidth(170)
            btn.setFixedHeight(50)
            btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

            # Mark taken slots disabled — styling handled by QSS (no inline setStyleSheet)
            if slot in taken_slots:
                btn.setEnabled(False)
            else:
                btn.setEnabled(True)

            # Optional: store a property for debug or advanced QSS (not required)
            btn.setProperty("taken", slot in taken_slots)

            # Add to grid, center the widget inside its cell
            self.time_slots_grid.addWidget(btn, row, col, alignment=Qt.AlignmentFlag.AlignCenter)

    def on_date_changed(self, date):
        self.refresh_appointments()
        self.update_time_slots()
        self.update_date_label()

    def update_date_label(self):
        date = self.date_edit.date()
        day_name = date.toString("dddd")
        date_str = date.toString("MMMM dd, yyyy")
        self.date_label.setText(f"{day_name}, {date_str}")

if __name__ == "__main__":
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    window = AppointmentsPage()
    window.show()
    sys.exit(app.exec())