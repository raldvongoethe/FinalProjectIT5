from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox, QPushButton, QDateEdit, QTimeEdit
from PyQt6.QtCore import Qt, QDate, QTime

class AddAppointmentDialog(QDialog):
    def __init__(self, parent=None, appt_data=None):
        super().__init__(parent)
        self.setWindowTitle("Add Appointment" if appt_data is None else "Edit Appointment")
        self.setMinimumWidth(400)
        with open("styles/add_appointment_style.qss", "r") as f:
            self.setStyleSheet(f.read())
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(24, 24, 24, 24)

        # Patient Name
        layout.addWidget(QLabel("Patient Name:"))
        self.patient_input = QLineEdit()
        layout.addWidget(self.patient_input)

        # Date
        layout.addWidget(QLabel("Date:"))
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        layout.addWidget(self.date_input)

        # Time
        layout.addWidget(QLabel("Time:"))
        self.time_input = QTimeEdit()
        self.time_input.setTime(QTime.currentTime())
        layout.addWidget(self.time_input)

        # Treatment
        layout.addWidget(QLabel("Treatment:"))
        self.treatment_input = QComboBox()
        self.treatment_input.addItems(["Cleaning", "Root Canal", "Filling", "Extraction", "Other"])
        layout.addWidget(self.treatment_input)

        # Status
        layout.addWidget(QLabel("Status:"))
        self.status_input = QComboBox()
        self.status_input.addItems(["Scheduled", "Completed", "Cancelled"])
        layout.addWidget(self.status_input)

        # Buttons
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        self.save_btn = QPushButton("Save")
        self.save_btn.setObjectName("saveBtn")
        self.save_btn.clicked.connect(self.accept)
        btn_row.addWidget(self.save_btn)
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.setObjectName("cancelBtn")
        self.cancel_btn.clicked.connect(self.reject)
        btn_row.addWidget(self.cancel_btn)
        layout.addLayout(btn_row)

        # If editing, prefill fields
        if appt_data:
            self.patient_input.setText(appt_data.get("patient", ""))
            self.date_input.setDate(QDate.fromString(appt_data.get("date", QDate.currentDate().toString("yyyy-MM-dd")), "yyyy-MM-dd"))
            self.time_input.setTime(QTime.fromString(appt_data.get("time", QTime.currentTime().toString("HH:mm")), "HH:mm"))
            idx = self.treatment_input.findText(appt_data.get("treatment", ""))
            if idx >= 0:
                self.treatment_input.setCurrentIndex(idx)
            idx = self.status_input.findText(appt_data.get("status", ""))
            if idx >= 0:
                self.status_input.setCurrentIndex(idx)

    def get_data(self):
        return {
            "patient": self.patient_input.text(),
            "date": self.date_input.date().toString("yyyy-MM-dd"),
            "time": self.time_input.time().toString("HH:mm"),
            "treatment": self.treatment_input.currentText(),
            "status": self.status_input.currentText()
        }