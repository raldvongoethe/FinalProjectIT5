import os
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QFrame, QPushButton,
    QHBoxLayout, QScrollArea, QSizePolicy, QDialog,
    QGridLayout, QDialogButtonBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QPixmap


class PatientAppointments(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("AppointmentsPage")

        # Main root layout
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # Header
        header = QFrame()
        header.setObjectName("Header")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 10, 20, 10)
        title_label = QLabel("Gigi Den Care - Patient Portal")
        title_label.setObjectName("HeaderTitle")
        welcome_label = QLabel("Welcome, John Doe")
        welcome_label.setObjectName("WelcomeLabel")
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(welcome_label)
        root_layout.addWidget(header)

        # Scroll container for content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QWidget()
        scroll.setWidget(container)
        main_layout = QVBoxLayout(container)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Page title
        title = QLabel("My Dental Appointments")
        title.setObjectName("PageTitle")
        subtitle = QLabel("View and manage your upcoming and past dental appointments")
        subtitle.setObjectName("PageSubtitle")
        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Upcoming Appointments
        upcoming_card = self.create_card("📅 Upcoming Appointments", "Your scheduled appointments")
        upcoming_container = QWidget()
        upcoming_layout = QVBoxLayout(upcoming_container)
        upcoming_layout.setSpacing(12)
        upcoming_layout.setContentsMargins(0, 10, 0, 0)
        self.upcoming_appts = [
            {"procedure": "Dental Cleaning", "doctor": "Dr. Gigi Smith", "specialty": "General Dentistry",
             "date": "1/18/2024", "time": "10:30 AM", "location": "Chair 1", "status": "confirmed",
             "contact": "(555) 123-4567", "notes": "Routine dental cleaning and fluoride treatment."},
            {"procedure": "Root Canal", "doctor": "Dr. Sarah Brown", "specialty": "Endodontics",
             "date": "2/15/2024", "time": "2:00 PM", "location": "Surgery Room 1", "status": "pending",
             "contact": "(555) 123-4567", "notes": "Endodontic procedure for tooth #12."}
        ]
        for appt in self.upcoming_appts:
            item_frame = self.add_appointment_item(appt, is_upcoming=True)
            upcoming_layout.addWidget(item_frame)
        upcoming_card.layout().addWidget(upcoming_container)
        main_layout.addWidget(upcoming_card)

        # Past Appointments
        past_card = self.create_card("🕑 Past Appointments", "Your appointment history")
        past_container = QWidget()
        past_layout = QVBoxLayout(past_container)
        past_layout.setSpacing(12)
        past_layout.setContentsMargins(0, 10, 0, 0)
        self.past_appts = [
            {"procedure": "Orthodontic Consultation", "doctor": "Dr. Maria Wilson", "specialty": "Orthodontics",
             "date": "1/10/2024", "time": "9:00 AM", "location": "Room 2", "status": "completed",
             "contact": "(555) 123-4567", "notes": "Initial consultation for braces."},
            {"procedure": "Tooth Extraction", "doctor": "Dr. James Johnson", "specialty": "Oral Surgery",
             "date": "1/5/2024", "time": "3:30 PM", "location": "Surgery Room 2", "status": "cancelled",
             "contact": "(555) 123-4567", "notes": "Extraction of wisdom tooth."}
        ]
        for appt in self.past_appts:
            item_frame = self.add_appointment_item(appt, is_upcoming=False)
            past_layout.addWidget(item_frame)
        past_card.layout().addWidget(past_container)
        main_layout.addWidget(past_card)

        # CTA section
        cta_card = QFrame()
        cta_card.setObjectName("CTASection")
        cta_layout = QHBoxLayout(cta_card)
        cta_layout.setContentsMargins(20, 18, 20, 18)
        cta_label = QLabel("Need to schedule another appointment?\nBook your next visit with just a few clicks")
        cta_label.setObjectName("CTAText")
        book_btn = QPushButton("Book Now")
        book_btn.setObjectName("BookNowBtn")
        cta_layout.addWidget(cta_label)
        cta_layout.addStretch()
        cta_layout.addWidget(book_btn)
        main_layout.addWidget(cta_card)

        # Contact section
        contact_card = QFrame()
        contact_card.setObjectName("ContactSection")
        contact_layout = QVBoxLayout(contact_card)
        contact_layout.setContentsMargins(20, 14, 20, 14)
        contact_label = QLabel("📞 Need to reschedule or have questions?\nCall us at (555) 123-CARE or email info@clinic.com")
        contact_label.setObjectName("ContactText")
        contact_layout.addWidget(contact_label)
        main_layout.addWidget(contact_card)

        root_layout.addWidget(scroll)

        # Load styles
        self.apply_styles()

    def create_card(self, title, subtitle=None):
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 15)
        layout.setSpacing(8)

        title_label = QLabel(title)
        title_label.setObjectName("CardTitle")
        layout.addWidget(title_label)

        if subtitle:
            subtitle_label = QLabel(subtitle)
            subtitle_label.setObjectName("CardSubtitle")
            layout.addWidget(subtitle_label)

        return card

    def add_appointment_item(self, appt, is_upcoming):
        frame = QFrame()
        frame.setObjectName("AppointmentItem")
        frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        layout = QHBoxLayout(frame)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(16)

        # Left avatar (person icon, adjusted for comfort: larger size, centered)
        avatar_frame = QFrame()
        avatar_frame.setObjectName(f"Avatar_{appt['status'].capitalize()}")
        avatar_frame.setFixedSize(48, 48)  # Larger for comfort (was 40px)
        avatar_frame.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        avatar_layout = QVBoxLayout(avatar_frame)
        avatar_layout.setContentsMargins(0, 0, 0, 0)
        avatar_layout.setSpacing(0)
        avatar_icon = QLabel()
        avatar_icon.setText("👤")  # Person icon
        avatar_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar_icon.setStyleSheet("font-size: 24px;")  # Larger emoji for better visibility
        avatar_layout.addWidget(avatar_icon)

        # Info section (with extra left margin for avatar comfort)
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)
        info_layout.setContentsMargins(12, 0, 0, 0)  # Adjusted left margin for breathing room
        lbl_procedure = QLabel(appt['procedure'])
        lbl_procedure.setObjectName("ApptTitle")
        lbl_doctor = QLabel(f"with {appt['doctor']}")
        lbl_doctor.setObjectName("ApptDoctor")
        lbl_specialty = QLabel(appt['specialty'])
        lbl_specialty.setObjectName("ApptSpecialty")
        lbl_meta = QLabel(f"{appt['date']} {appt['time']} {appt['location']}")
        lbl_meta.setObjectName("ApptMeta")
        info_layout.addWidget(lbl_procedure)
        info_layout.addWidget(lbl_doctor)
        info_layout.addWidget(lbl_specialty)
        info_layout.addWidget(lbl_meta)

        # Right status and buttons
        right_layout = QVBoxLayout()
        right_layout.setSpacing(8)
        right_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        lbl_status = QLabel(appt['status'].capitalize())
        lbl_status.setObjectName(f"Status_{appt['status'].capitalize()}")
        lbl_status.setAlignment(Qt.AlignmentFlag.AlignRight)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)
        btn_details = QPushButton("Details")
        btn_details.setObjectName("DetailsBtn")
        btn_details.clicked.connect(lambda: self.show_details(appt))
        btn_row.addWidget(btn_details)

        if is_upcoming:
            btn_cancel = QPushButton("Cancel")
            btn_cancel.setObjectName("CancelBtn")
            btn_row.addWidget(btn_cancel)

        right_layout.addWidget(lbl_status)
        right_layout.addLayout(btn_row)

        layout.addWidget(avatar_frame)
        layout.addLayout(info_layout, stretch=1)
        layout.addLayout(right_layout)

        frame.adjustSize()
        frame.setMinimumHeight(100)

        return frame

    def show_details(self, appt):
        dialog = QDialog(self)
        dialog.setObjectName("DetailsDialog")
        dialog.setWindowTitle("Appointment Details")
        dialog.setModal(True)

        layout = QVBoxLayout(dialog)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title and subtitle
        title = QLabel("Appointment Details")
        title.setObjectName("DialogTitle")
        subtitle = QLabel("Complete information about your appointment")
        subtitle.setObjectName("DialogSubtitle")
        layout.addWidget(title)
        layout.addWidget(subtitle)

        # Grid for details
        grid = QGridLayout()
        grid.setColumnStretch(1, 1)
        grid.setSpacing(8)

        labels = [
            ("Date & Time", f"{appt['date']} at {appt['time']}"),
            ("Doctor", appt['doctor']),
            ("Specialty", appt['specialty']),
            ("Location", appt['location']),
            ("Contact", appt['contact']),
            ("Status", appt['status'].capitalize())
        ]
        for row, (key, value) in enumerate(labels):
            key_label = QLabel(key)
            key_label.setObjectName("DetailKey")
            value_label = QLabel(value)
            value_label.setObjectName("DetailValue")
            if key == "Status":
                value_label.setObjectName(f"Status_{appt['status'].capitalize()}")
            grid.addWidget(key_label, row, 0)
            grid.addWidget(value_label, row, 1)

        layout.addLayout(grid)

        # Notes
        notes_title = QLabel("Notes")
        notes_title.setObjectName("DetailKey")
        notes_value = QLabel(appt['notes'])
        notes_value.setObjectName("NotesValue")
        notes_value.setWordWrap(True)
        layout.addWidget(notes_title)
        layout.addWidget(notes_value)

        # Close button
        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        button_box.rejected.connect(dialog.reject)
        layout.addWidget(button_box)

        dialog.exec()

    def apply_styles(self):
        base_path = os.path.dirname(__file__)
        try:
            with open(os.path.join(base_path, "patient_appointments.qss"), "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print("Failed to load patient_appointments.qss:", e)