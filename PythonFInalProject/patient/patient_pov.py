import os
import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QScrollArea, QFrame, QListWidget, QListWidgetItem,
    QSizePolicy, QStackedWidget
)
from PyQt6.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt

# === IMPORT PAGES ===
try:
    from patient.booking_page import BookingPage
except Exception:
    from PyQt6.QtWidgets import QVBoxLayout
    class BookingPage(QWidget):
        def __init__(self):
            super().__init__()
            self.setObjectName("BookingPage")
            layout = QVBoxLayout(self)
            layout.addWidget(QLabel("Booking Page Placeholder"))

try:
    from patient.patient_appointments import PatientAppointments
except Exception:
    class PatientAppointments(QWidget):
        def __init__(self):
            super().__init__()
            self.setObjectName("AppointmentsPage")
            layout = QVBoxLayout(self)
            layout.addWidget(QLabel("Appointments Page Placeholder"))

try:
    from patient.bill import Bill
except Exception:
    class Bill(QWidget):
        def __init__(self):
            super().__init__()
            self.setObjectName("BillPage")
            layout = QVBoxLayout(self)
            layout.addWidget(QLabel("Bills Page Placeholder"))

# New: Import Alerts page
try:
    from patient.alerts import Alerts  # Assuming alerts.py is in the patient directory
except Exception:
    class Alerts(QWidget):
        def __init__(self):
            super().__init__()
            self.setObjectName("AlertsPage")
            layout = QVBoxLayout(self)
            layout.addWidget(QLabel("Alerts Page Placeholder"))

# === DASHBOARD PAGE (content only, no header) ===
class PatientDashboard(QWidget):
    def __init__(self, switch_page_callback):
        super().__init__()
        self.setObjectName("DashboardPage")
        self.switch_page_callback = switch_page_callback

        # Scrollable container
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QWidget()
        scroll.setWidget(container)
        main_layout = QVBoxLayout(container)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # ===== WELCOME CARD =====
        welcome_card = QFrame()
        welcome_card.setObjectName("WelcomeCard")
        wc_layout = QVBoxLayout(welcome_card)

        title = QLabel("Welcome back, John Doe! 👋")
        title.setObjectName("WelcomeTitle")
        subtitle = QLabel("How are you feeling today?")
        subtitle.setObjectName("WelcomeSubtitle")

        wc_layout.addWidget(title)
        wc_layout.addWidget(subtitle)
        main_layout.addWidget(welcome_card)

        # ===== QUICK ACTION CARDS =====
        quick_actions = QHBoxLayout()
        quick_actions.addWidget(self.create_action_card("📅 Book Appointment", lambda: self.switch_page_callback("booking")))
        quick_actions.addWidget(self.create_action_card("🦷 My Appointments", lambda: self.switch_page_callback("appointments")))
        quick_actions.addWidget(self.create_action_card("💳 My Bills", lambda: self.switch_page_callback("bills")))
        quick_actions.addWidget(self.create_action_card("🔔 Alerts", lambda: self.switch_page_callback("alerts")))  # New: Alerts action card
        quick_actions.addWidget(self.create_action_card("📞 Contact Us"))
        main_layout.addLayout(quick_actions)

        # ===== UPCOMING APPOINTMENTS =====
        upcoming_card = self.create_card("Upcoming Appointments")
        upcoming_list = QListWidget()
        upcoming_list.setMinimumHeight(140)
        for text, status in [
            ("Dental Cleaning - Oct 5, 2025", "Confirmed"),
            ("Check-up - Oct 10, 2025", "Pending")
        ]:
            item = QListWidgetItem()
            widget = self.create_status_item(text, status)
            item.setSizeHint(widget.sizeHint())
            upcoming_list.addItem(item)
            upcoming_list.setItemWidget(item, widget)
        upcoming_card.layout().addWidget(upcoming_list)
        main_layout.addWidget(upcoming_card)

        # ===== RECENT BILLS =====
        bills_card = self.create_card("Recent Bills")
        bills_list = QListWidget()
        bills_list.setMinimumHeight(120)
        for text, status in [
            ("₱1500", "Paid"),
            ("₱2500", "Unpaid")
        ]:
            item = QListWidgetItem()
            widget = self.create_status_item(text, status)
            item.setSizeHint(widget.sizeHint())
            bills_list.addItem(item)
            bills_list.setItemWidget(item, widget)
        bills_card.layout().addWidget(bills_list)
        main_layout.addWidget(bills_card)

        # ===== GRAPHS SECTION =====
        graphs_layout = QHBoxLayout()
        graphs_layout.addWidget(self.create_graph_card("My Dental Health Tracking", [1, 2, 3, 4], [80, 85, 90, 95], "line"))
        graphs_layout.addWidget(self.create_graph_card("My Spending Overview", ["Jan", "Feb", "Mar"], [1500, 2000, 2500], "bar"))
        main_layout.addLayout(graphs_layout)

        # ===== NOTIFICATIONS =====
        notif_card = self.create_card("Recent Notifications")
        notif_list = QListWidget()
        notif_list.addItem(QListWidgetItem("🔔 Reminder: Your appointment on Oct 5 is confirmed."))
        notif_list.addItem(QListWidgetItem("⚠️ Bill of ₱2500 is still unpaid."))
        notif_list.addItem(QListWidgetItem("🎉 Promo: 10% off for October bookings!"))
        notif_card.layout().addWidget(notif_list)
        main_layout.addWidget(notif_card)

        # ===== EMERGENCY CONTACT =====
        emergency_card = QFrame()
        emergency_card.setObjectName("EmergencyCard")
        e_layout = QVBoxLayout(emergency_card)
        emergency_title = QLabel("🚨 Emergency Contact")
        emergency_title.setObjectName("EmergencyTitle")
        emergency_label = QLabel("Call (555) 911-HELP for urgent medical assistance")
        emergency_label.setObjectName("EmergencyLabel")

        e_layout.addWidget(emergency_title)
        e_layout.addWidget(emergency_label)
        main_layout.addWidget(emergency_card)

        # Root
        root_layout = QVBoxLayout(self)
        root_layout.addWidget(scroll)

    def create_card(self, title, subtitle=None):
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        title_label = QLabel(title)
        title_label.setObjectName("CardTitle")
        layout.addWidget(title_label)

        if subtitle:
            subtitle_label = QLabel(subtitle)
            subtitle_label.setObjectName("CardSubtitle")
            layout.addWidget(subtitle_label)

        return card

    def create_action_card(self, text, callback=None):
        card = QFrame()
        card.setObjectName("ActionCard")
        layout = QVBoxLayout(card)
        btn = QPushButton(text)
        btn.setObjectName("ActionBtn")
        if callback:
            btn.clicked.connect(callback)
        layout.addWidget(btn, alignment=Qt.AlignmentFlag.AlignCenter)
        return card

    def create_status_item(self, text, status):
        widget = QFrame()
        widget.setObjectName("StatusItem")
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(12, 6, 12, 6)
        layout.setSpacing(10)

        lbl_text = QLabel(text)
        lbl_text.setObjectName("StatusText")

        lbl_status = QLabel(status)
        lbl_status.setMinimumWidth(80)
        lbl_status.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        if status.lower() == "confirmed":
            lbl_status.setObjectName("StatusConfirmed")
        elif status.lower() == "pending":
            lbl_status.setObjectName("StatusPending")
        elif status.lower() == "paid":
            lbl_status.setObjectName("StatusPaid")
        elif status.lower() == "unpaid":
            lbl_status.setObjectName("StatusUnpaid")

        layout.addWidget(lbl_text, stretch=2)
        layout.addWidget(lbl_status, stretch=1)

        widget.setMinimumHeight(36)
        return widget

    def create_graph_card(self, title, x, y, graph_type="line"):
        card = self.create_card(title)
        fig, ax = plt.subplots(figsize=(5, 3))
        if graph_type == "line":
            ax.plot(x, y, marker="o", color="#2980b9")
        else:
            ax.bar(x, y, color="#5dade2")
        ax.set_title(title, fontsize=10)
        fig.tight_layout()
        canvas = FigureCanvas(fig)
        canvas.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        canvas.setMinimumHeight(300)
        card.layout().addWidget(canvas)
        return card

# === MAIN WINDOW ===
class PatientPOV(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Patient Portal")
        self.setGeometry(100, 100, 1200, 780)

        # Global Header
        self.header = QFrame()
        self.header.setObjectName("HeaderBar")
        header_layout = QHBoxLayout(self.header)
        header_layout.setContentsMargins(20, 10, 20, 10)

        app_name = QLabel("Gigi Den Care - Patient Portal")
        app_name.setObjectName("AppName")
        username = QLabel("Welcome, John Doe")
        username.setObjectName("Username")
        logout_btn = QPushButton("Logout")
        logout_btn.setObjectName("LogoutBtn")

        header_layout.addWidget(app_name, alignment=Qt.AlignmentFlag.AlignLeft)
        header_layout.addStretch()
        header_layout.addWidget(username)
        header_layout.addWidget(logout_btn)

        # Central stack
        self.stack = QStackedWidget()
        self.dashboard = PatientDashboard(self.switch_page)
        self.booking = BookingPage()
        self.appointments = PatientAppointments()
        self.bills = Bill()
        self.alerts = Alerts()  # New: Instantiate Alerts page

        self.stack.addWidget(self.dashboard)
        self.stack.addWidget(self.booking)
        self.stack.addWidget(self.appointments)
        self.stack.addWidget(self.bills)
        self.stack.addWidget(self.alerts)  # New: Add Alerts to stack

        # Navigation bar
        nav_layout = QHBoxLayout()
        for btn_text, page in [
            ("🏠 Home", "dashboard"),
            ("📅 Book", "booking"),
            ("🦷 Appointments", "appointments"),
            ("💳 Bills", "bills"),
            ("🔔 Alerts", "alerts")  # Updated: Point to alerts page
        ]:
            nav_btn = QPushButton(btn_text)
            nav_btn.setObjectName("NavBtn")
            nav_btn.setCheckable(True)
            nav_btn.clicked.connect(lambda _, p=page, b=nav_btn: self.switch_page(p, b))
            nav_layout.addWidget(nav_btn)

        self.nav_buttons = nav_layout

        # Root layout: Header + Stack + Nav
        root_layout = QVBoxLayout(self)
        root_layout.addWidget(self.header)
        root_layout.addWidget(self.stack)
        root_layout.addLayout(nav_layout)

        # Apply styles
        self.apply_styles()

    def switch_page(self, page, btn=None):
        if page == "dashboard":
            self.stack.setCurrentWidget(self.dashboard)
        elif page == "booking":
            self.stack.setCurrentWidget(self.booking)
        elif page == "appointments":
            self.stack.setCurrentWidget(self.appointments)
        elif page == "bills":
            self.stack.setCurrentWidget(self.bills)
        elif page == "alerts":  # New: Handle alerts page
            self.stack.setCurrentWidget(self.alerts)

        # Update nav button states
        if btn:
            for i in range(self.nav_buttons.count()):
                w = self.nav_buttons.itemAt(i).widget()
                if isinstance(w, QPushButton):
                    w.setChecked(w == btn)

    def apply_styles(self):
        base_path = os.path.dirname(__file__)
        try:
            with open(os.path.join(base_path, "dashboard.qss"), "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print("Failed to load dashboard.qss:", e)

        try:
            with open(os.path.join(base_path, "booking.qss"), "r", encoding="utf-8") as f:
                self.booking.setStyleSheet(f.read())
        except Exception as e:
            print("Failed to load booking.qss:", e)

        try:
            with open(os.path.join(base_path, "patient_appointments.qss"), "r", encoding="utf-8") as f:
                self.appointments.setStyleSheet(f.read())
        except Exception as e:
            print("Failed to load patient_appointments.qss:", e)

        try:
            with open(os.path.join(base_path, "bill.qss"), "r", encoding="utf-8") as f:
                self.bills.setStyleSheet(f.read())
        except Exception as e:
            print("Failed to load bill.qss:", e)

        try:
            with open(os.path.join(base_path, "alerts.qss"), "r", encoding="utf-8") as f:
                self.alerts.setStyleSheet(f.read())  # New: Apply alerts styles
        except Exception as e:
            print("Failed to load alerts.qss:", e)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PatientPOV()
    window.show()
    sys.exit(app.exec())