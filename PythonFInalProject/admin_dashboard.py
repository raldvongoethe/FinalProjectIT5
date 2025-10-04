
import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QFrame, QListWidget, QListWidgetItem,
    QScrollArea, QSizePolicy, QMessageBox, QStackedWidget
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from appointments import AppointmentsPage
from dental_charts import DentalChartsPage
from billing_payments import BillingPaymentsPage
from notification import NotificationPage

class AdminDashboard(QWidget):
    def __init__(self, login_window=None):
        super().__init__()
        self.login_window = login_window
        self.setWindowTitle("Gigi Den Care - Admin Dashboard")
        self.showMaximized()
        self.setWindowState(self.windowState() | Qt.WindowState.WindowMaximized)

        # Load stylesheet
        with open("styles/admin_dashboard_style.qss", "r") as f:
            self.setStyleSheet(f.read())

        # Main horizontal layout: sidebar + main content
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(260)
        sidebar_layout = QVBoxLayout()
        sidebar_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(0)

        # Logo and title
        logo_row = QHBoxLayout()
        logo_row.setAlignment(Qt.AlignmentFlag.AlignLeft)
        logo_label = QLabel()
        pixmap = QPixmap("assets/logo.png")
        if not pixmap.isNull():
            pixmap = pixmap.scaled(40, 40, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            logo_label.setPixmap(pixmap)
        logo_label.setObjectName("sidebarLogo")
        logo_label.setFixedSize(48, 48)
        logo_text = QLabel("Gigi Den Care - Admin Portal")
        logo_text.setObjectName("sidebarTitle")
        logo_row.addWidget(logo_label)
        logo_row.addSpacing(8)
        logo_row.addWidget(logo_text)
        logo_row.addStretch()
        logo_row_frame = QFrame()
        logo_row_frame.setLayout(logo_row)
        logo_row_frame.setObjectName("sidebarLogoRow")
        sidebar_layout.addWidget(logo_row_frame)
        sidebar_layout.addSpacing(20)

        # Sidebar navigation buttons
        self.sidebar_buttons = []
        nav_items = [
            ("Dashboard", True),
            ("Appointments", False),
            ("Dental Charts", False),
            ("Billing", False),
            ("Notifications", False)
        ]
        for name, selected in nav_items:
            btn = QPushButton(name)
            btn.setObjectName("sidebarBtn")
            btn.setCheckable(True)
            btn.setChecked(selected)
            btn.clicked.connect(self.handle_sidebar_nav)
            sidebar_layout.addWidget(btn)
            self.sidebar_buttons.append(btn)
        sidebar_layout.addStretch()
        sidebar.setLayout(sidebar_layout)
        main_layout.addWidget(sidebar)

        # Main content area with scroll
        content_scroll = QScrollArea()
        content_scroll.setWidgetResizable(True)
        content_scroll.setObjectName("dashboardScrollArea")
        content_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        content_layout.setContentsMargins(40, 30, 40, 30)
        content_layout.setSpacing(24)

        # Top bar: title, welcome, logout
        topbar_layout = QHBoxLayout()
        topbar_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        topbar_layout.setContentsMargins(0, 0, 0, 0)
        title_col = QVBoxLayout()
        title_col.setSpacing(2)
        dashboard_title = QLabel("Dental Practice Dashboard")
        dashboard_title.setObjectName("dashboardTitle")
        welcome_label = QLabel("Welcome back, Dr. Gigi! Here's what's happening at your dental clinic today.")
        welcome_label.setObjectName("dashboardWelcome")
        title_col.addWidget(dashboard_title)
        title_col.addWidget(welcome_label)
        topbar_layout.addLayout(title_col)
        topbar_layout.addStretch()
        user_label = QLabel("Welcome, Dr. Gigi - Dentist")
        user_label.setObjectName("dashboardUser")
        user_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        topbar_layout.addWidget(user_label)
        logout_btn = QPushButton("Logout")
        logout_btn.setObjectName("logoutBtn")
        logout_btn.setFixedHeight(32)
        logout_btn.setFixedWidth(90)
        logout_btn.clicked.connect(self.handle_logout)
        topbar_layout.addWidget(logout_btn)
        content_layout.addLayout(topbar_layout)

        # Graphs row (Monthly Revenue & Appointments, Treatment Distribution)
        graphs_row = QHBoxLayout()
        graphs_row.setSpacing(24)
        graphs_row.setContentsMargins(0, 0, 0, 0)
        graphs_row.setAlignment(Qt.AlignmentFlag.AlignTop)
        # Monthly Revenue & Appointments Graph
        revenue_card = QFrame()
        revenue_card.setObjectName("graphContainer")
        revenue_layout = QVBoxLayout()
        revenue_title = QLabel("\U0001F4C8 Monthly Revenue & Appointments")
        revenue_title.setStyleSheet("font-weight: 500; color: #0d47a1; font-size: 16px;")
        revenue_layout.addWidget(revenue_title)
        revenue_canvas = FigureCanvas(self.create_revenue_figure())
        revenue_layout.addWidget(revenue_canvas)
        revenue_card.setLayout(revenue_layout)
        revenue_card.setMinimumWidth(480)
        revenue_card.setMinimumHeight(320)
        graphs_row.addWidget(revenue_card)
        # Treatment Distribution Graph
        treatment_card = QFrame()
        treatment_card.setObjectName("graphContainer")
        treatment_layout = QVBoxLayout()
        treatment_title = QLabel("\U0001F4CA Treatment Distribution")
        treatment_title.setStyleSheet("font-weight: 500; color: #0d47a1; font-size: 16px;")
        treatment_layout.addWidget(treatment_title)
        treatment_canvas = FigureCanvas(self.create_treatment_figure())
        treatment_layout.addWidget(treatment_canvas)
        treatment_card.setLayout(treatment_layout)
        treatment_card.setMinimumWidth(480)
        treatment_card.setMinimumHeight(320)
        graphs_row.addWidget(treatment_card)
        content_layout.addLayout(graphs_row)

        # Summary cards row
        cards_row = QHBoxLayout()
        cards_row.setSpacing(24)
        cards_row.setContentsMargins(0, 0, 0, 0)
        cards_row.setAlignment(Qt.AlignmentFlag.AlignTop)
        card_data = [
            ("Today's Appointments", "8", "+2 from yesterday", "\U0001F4C5", "#42a5f5"),
            ("Active Patients", "156", "+12 this month", "\U0001F465", "#43a047"),
            ("Pending Bills", "12", "$2,450 total", "\u0024", "#fb8c00"),
            ("Notifications", "5", "3 urgent items", "\U0001F514", "#e53935")
        ]
        for title, value, sub, icon, color in card_data:
            card = QFrame()
            card.setObjectName("summaryCard")
            card.setStyleSheet(f"border-left: 6px solid {color}; background: #fff; border-radius: 12px; box-shadow: 0 2px 8px rgba(33,150,243,0.08); border: 1px solid #e3f2fd;")
            card_layout = QHBoxLayout(card)
            card_layout.setContentsMargins(18, 12, 18, 12)
            card_layout.setSpacing(12)
            icon_label = QLabel(icon)
            icon_label.setStyleSheet(f"font-size: 22px; color: {color};")
            card_layout.addWidget(icon_label)
            title_col = QVBoxLayout()
            card_title = QLabel(f"<b>{title}</b>")
            card_title.setStyleSheet("font-size: 15px;")
            sub_label = QLabel(sub)
            sub_label.setStyleSheet("font-size: 13px; color: #888;")
            title_col.addWidget(card_title)
            title_col.addWidget(sub_label)
            card_layout.addLayout(title_col)
            card_layout.addStretch()
            value_label = QLabel(value)
            value_label.setStyleSheet(f"font-size: 28px; color: {color}; font-weight: bold;")
            card_layout.addWidget(value_label)
            card.setMinimumWidth(220)
            card.setMinimumHeight(120)
            cards_row.addWidget(card)
        content_layout.addLayout(cards_row)

        # Today's Appointments Card
        appointments_card = QFrame()
        appointments_card.setObjectName("dashboardCard")
        appointments_card.setMinimumHeight(340)
        appointments_card.setMaximumHeight(500)
        appointments_card.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.MinimumExpanding)
        appointments_layout = QVBoxLayout()
        appointments_layout.setSpacing(20)
        appointments_layout.setContentsMargins(32, 24, 32, 24)
        appointments_title_row = QHBoxLayout()
        appointments_icon = QLabel("\U0001F4C5")
        appointments_icon.setStyleSheet("font-size: 18px; color: #42a5f5;")
        appointments_title = QLabel("<b>Today's Appointments</b>")
        appointments_title.setStyleSheet("font-size: 16px;")
        appointments_title_row.addWidget(appointments_icon)
        appointments_title_row.addWidget(appointments_title)
        appointments_title_row.addStretch()
        appointments_layout.addLayout(appointments_title_row)
        appointments_sub = QLabel("Scheduled appointments for today")
        appointments_sub.setStyleSheet("font-size: 13px; color: #888;")
        appointments_layout.addWidget(appointments_sub)
        # Dummy appointments
        appts = [
            ("JD", "John Doe", "9:00 AM", "Cleaning"),
            ("JS", "Jane Smith", "10:30 AM", "Root Canal"),
            ("MJ", "Mike Johnson", "2:00 PM", "Filling"),
            ("SW", "Sarah Wilson", "3:30 PM", "Extraction")
        ]
        for initials, name, time, treatment in appts:
            row = QHBoxLayout()
            row.setSpacing(24)
            avatar = QLabel(initials)
            avatar.setStyleSheet("background: #bbdefb; color: #0d47a1; border-radius: 16px; min-width: 32px; min-height: 32px; font-weight: bold; font-size: 15px; text-align: center; padding: 6px 0px;")
            avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
            row.addWidget(avatar)
            info_col = QVBoxLayout()
            info_col.setSpacing(0)
            name_label = QLabel(f"<b>{name}</b>")
            name_label.setStyleSheet("font-size: 16px; min-width: 180px; max-width: 300px; text-align: left;")
            info_col.addWidget(name_label)
            time_label = QLabel(time)
            time_label.setStyleSheet("font-size: 13px; color: #666;")
            info_col.addWidget(time_label)
            row.addLayout(info_col)
            row.addStretch()
            treatment_btn = QPushButton(treatment)
            treatment_btn.setStyleSheet("background: #e3f2fd; color: #42a5f5; border-radius: 8px; padding: 4px 12px; font-size: 13px;")
            treatment_btn.setEnabled(False)
            row.addWidget(treatment_btn)
            appointments_layout.addLayout(row)
        appointments_card.setLayout(appointments_layout)
        content_layout.addWidget(appointments_card)

        # Recent Activity Card
        activity_card = QFrame()
        activity_card.setObjectName("dashboardCard")
        activity_card.setMinimumHeight(260)
        activity_card.setMaximumHeight(320)
        activity_layout = QVBoxLayout()
        activity_layout.setSpacing(12)
        activity_layout.setContentsMargins(24, 18, 24, 18)
        activity_title = QLabel("Recent Activity")
        activity_title.setObjectName("recentActivityTitle")
        activity_layout.addWidget(activity_title)
        activity_scroll = QScrollArea()
        activity_scroll.setWidgetResizable(True)
        activity_scroll.setStyleSheet("border: none;")
        activity_scroll_widget = QWidget()
        activity_scroll_layout = QVBoxLayout(activity_scroll_widget)
        activity_scroll_layout.setSpacing(12)
        activity_scroll_layout.setContentsMargins(0, 0, 0, 0)
        # Dummy activity data
        activities = [
            ("registered", "New patient registered: Emma Davis", "2 hours ago"),
            ("appointment", "Appointment confirmed: Mike Johnson", "4 hours ago"),
            ("billing", "Payment received: $150 for dental cleaning - Jane Smith", "6 hours ago"),
            ("registered", "New patient registered: John Doe", "8 hours ago"),
            ("appointment", "Appointment confirmed: Jane Smith", "10 hours ago"),
            ("billing", "Payment received: $200 for root canal - Sarah Wilson", "12 hours ago"),
            ("registered", "New patient registered: Mike Johnson", "14 hours ago")
        ]
        color_map = {
            "registered": "#43a047",   # Green
            "billing": "#fb8c00",      # Orange
            "appointment": "#1976d2"   # Blue
        }
        for typ, text, time in activities:
            frame = QFrame()
            frame.setStyleSheet("background: transparent; border: none;")
            frame_layout = QHBoxLayout(frame)
            frame_layout.setSpacing(10)
            frame_layout.setContentsMargins(0, 0, 0, 0)
            dot = QLabel()
            dot.setFixedSize(16, 16)
            dot.setStyleSheet(f"background: {color_map[typ]}; border-radius: 8px; margin-right: 8px;")
            frame_layout.addWidget(dot)
            text_label = QLabel(text)
            text_label.setStyleSheet("font-size: 15px; color: #222;")
            frame_layout.addWidget(text_label)
            frame_layout.addStretch()
            time_label = QLabel(time)
            time_label.setStyleSheet("font-size: 12px; color: #888; margin-left: 12px;")
            frame_layout.addWidget(time_label)
            activity_scroll_layout.addWidget(frame)
        activity_scroll_widget.setLayout(activity_scroll_layout)
        activity_scroll.setWidget(activity_scroll_widget)
        activity_layout.addWidget(activity_scroll)
        activity_card.setLayout(activity_layout)
        content_layout.addWidget(activity_card)


        content_scroll.setWidget(content_widget)
        main_layout.addWidget(content_scroll)

        self.central_widget = QStackedWidget()
        # Dashboard page
        dashboard_page = QWidget()
        dashboard_layout = QHBoxLayout(dashboard_page)
        dashboard_layout.setContentsMargins(0, 0, 0, 0)
        dashboard_layout.setSpacing(0)
        dashboard_layout.addWidget(content_scroll)
        self.central_widget.addWidget(dashboard_page)
        # Appointments page
        self.appointments_page = AppointmentsPage()
        self.central_widget.addWidget(self.appointments_page)
        # Dental Charts page
        self.dental_charts_page = DentalChartsPage()
        self.central_widget.addWidget(self.dental_charts_page)
        # Billing & Payments page
        self.billing_payments_page = BillingPaymentsPage()
        self.central_widget.addWidget(self.billing_payments_page)
        # Notification page
        self.notification_page = NotificationPage()
        self.central_widget.addWidget(self.notification_page)
        main_layout.addWidget(self.central_widget)
        self.central_widget.setCurrentIndex(0)

    def handle_sidebar_nav(self):
        sender = self.sender()
        # Only proceed if sender is a QPushButton
        from PyQt6.QtWidgets import QPushButton
        if not isinstance(sender, QPushButton):
            return
        for btn in self.sidebar_buttons:
            btn.setChecked(False)
        sender.setChecked(True)
        text = sender.text() if hasattr(sender, 'text') else ''
        if text == "Dashboard":
            self.show_dashboard()
        elif text == "Appointments":
            self.show_appointments()
        elif text == "Dental Charts":
            self.show_dental_charts()
        elif text == "Billing":
            self.show_billing_payments()
        elif text == "Notifications":
            self.show_notifications()
        else:
            from PyQt6.QtWidgets import QMessageBox
            QMessageBox.information(self, text, f"{text} section coming soon!")

    def show_dashboard(self):
        self.central_widget.setCurrentIndex(0)

    def show_appointments(self):
        self.central_widget.setCurrentIndex(1)

    def show_dental_charts(self):
        self.central_widget.setCurrentIndex(2)

    def show_billing_payments(self):
        self.central_widget.setCurrentIndex(3)

    def show_notifications(self):
        self.central_widget.setCurrentIndex(4)

    def create_revenue_figure(self):
        fig = Figure(figsize=(4, 2.5))
        ax = fig.add_subplot(111)
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
        revenue = [12000, 14500, 13800, 16000, 18000, 20000]
        appointments = [90, 110, 100, 120, 130, 140]
        ax.plot(months, revenue, color="#42a5f5", marker="o", label="Revenue")
        ax.plot(months, appointments, color="#90caf9", marker="o", label="Appointments")
        ax.set_ylabel("Amount / Count")
        ax.set_title("")
        ax.legend()
        ax.grid(True, linestyle=":", alpha=0.3)
        fig.tight_layout()
        return fig

    def create_treatment_figure(self):
        fig = Figure(figsize=(4, 2.5))
        ax = fig.add_subplot(111)
        labels = ["Cleanings", "Fillings", "Root Canals", "Extractions", "Other"]
        sizes = [45, 25, 15, 10, 5]
        colors = ["#90caf9", "#64b5f6", "#1976d2", "#42a5f5", "#b3e5fc"]
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.0f%%', colors=colors, textprops={'color':"#0d47a1"})
        ax.set_title("")
        fig.tight_layout()
        return fig

    def handle_logout(self):
        self.close()
        if self.login_window:
            self.login_window.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AdminDashboard()
    window.show()
    sys.exit(app.exec())
