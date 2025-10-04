import os
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QFrame, QPushButton,
    QHBoxLayout, QScrollArea, QSizePolicy, QDialog,
    QGridLayout, QDialogButtonBox, QTabWidget
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QPixmap


class Alerts(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("AlertsPage")
        self.notifications = self.get_sample_notifications()  # Sample data
        self.calculate_counts()  # Initial counts

        # Scroll container for content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QWidget()
        scroll.setWidget(container)
        main_layout = QVBoxLayout(container)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Page title
        title = QLabel("Notifications")
        title.setObjectName("PageTitle")
        subtitle = QLabel("Stay updated with your dental appointments and oral health information")
        subtitle.setObjectName("PageSubtitle")
        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Top bar: Unread count + Mark All Read
        self.top_bar = self.create_top_bar()
        main_layout.addWidget(self.top_bar)

        # Urgent banner (conditional)
        self.urgent_banner = self.create_urgent_banner()
        main_layout.addWidget(self.urgent_banner)

        # Category tabs
        self.category_tabs = self.create_category_tabs()
        main_layout.addWidget(self.category_tabs)

        # All Notifications section
        all_notif_card = self.create_card("📋 All Notifications", "Your recent updates and alerts")
        self.notif_container = QWidget()
        self.notif_layout = QVBoxLayout(self.notif_container)
        self.notif_layout.setSpacing(12)
        self.notif_layout.setContentsMargins(0, 10, 0, 0)
        self.refresh_notifications()
        all_notif_card.layout().addWidget(self.notif_container)
        main_layout.addWidget(all_notif_card)

        # Root
        root_layout = QVBoxLayout(self)
        root_layout.addWidget(scroll)

        # Load styles
        self.apply_styles()
        self.update_ui_counts()  # Initial UI update

    def get_sample_notifications(self):
        return [
            {"title": "Appointment Reminder", "priority": "high", "category": "appointments", "description": "You have a dental appointment tomorrow at 10:30 AM with Dr. Gigi Smith", "date": "01/17/2024, 2:00 PM", "unread": True, "icon": "📅", "bg_color": "#ffebee"},
            {"title": "X-Ray Results Available", "priority": "medium", "category": "results", "description": "Your dental X-ray results from January 15th are now available for review", "date": "01/16/2024, 11:30 AM", "unread": True, "icon": "📊", "bg_color": "#fff3e0"},
            {"title": "Payment Due Reminder", "priority": "medium", "category": "payments", "description": "Your bill of $450 for root canal treatment is due in 3 days", "date": "01/16/2024, 9:00 AM", "unread": True, "icon": "💰", "bg_color": "#fff3e0"},
            {"title": "Appointment Confirmed", "priority": "low", "category": "appointments", "description": "Your appointment for February 15th at 2:00 PM has been confirmed", "date": "01/15/2024, 4:30 PM", "unread": False, "icon": "✅", "bg_color": "#e8f5e8"},
            {"title": "Profile Updated", "priority": "low", "category": "profile", "description": "Your contact information has been successfully updated", "date": "01/14/2024, 10:15 AM", "unread": False, "icon": "👤", "bg_color": "#e8f5e8"},
            {"title": "Payment Overdue", "priority": "high", "category": "payments", "description": "Your bill of $90 for dental checkup is now overdue. Please pay as soon as possible", "date": "01/13/2024, 8:00 AM", "unread": True, "icon": "⚠️", "bg_color": "#ffebee"}
        ]

    def calculate_counts(self):
        self.unread_count = sum(1 for n in self.notifications if n["unread"])
        self.urgent_count = sum(1 for n in self.notifications if n["unread"] and n["priority"] == "high")
        self.appointments_count = sum(1 for n in self.notifications if n["unread"] and n["category"] == "appointments")
        self.payments_count = sum(1 for n in self.notifications if n["unread"] and n["category"] == "payments")
        self.results_count = sum(1 for n in self.notifications if n["unread"] and n["category"] == "results")

    def create_top_bar(self):
        bar = QFrame()
        bar.setObjectName("TopBar")
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(0, 0, 0, 0)

        self.unread_label = QLabel(f"{self.unread_count} unread")
        self.unread_label.setObjectName("UnreadLabel")
        mark_all_btn = QPushButton("Mark All Read")
        mark_all_btn.setObjectName("MarkAllBtn")
        mark_all_btn.clicked.connect(self.mark_all_read)
        layout.addWidget(self.unread_label)
        layout.addStretch()
        layout.addWidget(mark_all_btn)

        return bar

    def create_urgent_banner(self):
        banner = QFrame()
        banner.setObjectName("UrgentBanner")
        layout = QVBoxLayout(banner)
        layout.setContentsMargins(16, 12, 16, 12)

        self.banner_title = QLabel(f"You have {self.urgent_count} urgent notifications")
        self.banner_title.setObjectName("BannerTitle")
        subtitle = QLabel("Please review and take action as needed")
        subtitle.setObjectName("BannerSubtitle")
        layout.addWidget(self.banner_title)
        layout.addWidget(subtitle)

        if self.urgent_count == 0:
            banner.hide()

        return banner

    def create_category_tabs(self):
        tabs = QFrame()
        tabs.setObjectName("CategoryTabs")
        layout = QHBoxLayout(tabs)
        layout.setSpacing(8)
        layout.setContentsMargins(0, 0, 0, 0)

        categories = [
            ("Urgent", str(self.urgent_count), "⚠️", "#ffebee"),
            ("Appointments", str(self.appointments_count), "📅", "#e3f2fd"),
            ("Payments", str(self.payments_count), "💰", "#fff3e0"),
            ("Results", str(self.results_count), "📊", "#e8f5e8")
        ]
        for label, count, icon, bg in categories:
            cat_frame = QFrame()
            cat_frame.setObjectName("CategoryTab")
            cat_layout = QVBoxLayout(cat_frame)
            cat_layout.setSpacing(4)
            cat_layout.setContentsMargins(12, 8, 12, 8)

            icon_label = QLabel(icon)
            icon_label.setObjectName("CategoryIcon")
            count_label = QLabel(count)
            count_label.setObjectName(f"CategoryCount_{label}")
            name_label = QLabel(label)
            name_label.setObjectName("CategoryName")

            cat_layout.addWidget(icon_label, alignment=Qt.AlignmentFlag.AlignCenter)
            cat_layout.addWidget(count_label, alignment=Qt.AlignmentFlag.AlignCenter)
            cat_layout.addWidget(name_label, alignment=Qt.AlignmentFlag.AlignCenter)

            layout.addWidget(cat_frame)

        return tabs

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

    def create_notification_item(self, notif):
        frame = QFrame()
        frame.setObjectName("NotificationItem")
        frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        if notif["unread"]:
            frame.setStyleSheet(f"background: {notif['bg_color']};")
        else:
            frame.setStyleSheet("")

        layout = QHBoxLayout(frame)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(16)

        # Left icon + title/desc
        left_layout = QVBoxLayout()
        left_layout.setSpacing(4)
        icon_label = QLabel(notif["icon"])
        icon_label.setObjectName("NotifIcon")
        title_label = QLabel(notif["title"])
        title_label.setObjectName("NotifTitle")
        desc_label = QLabel(notif["description"])
        desc_label.setObjectName("NotifDesc")
        desc_label.setWordWrap(True)
        date_label = QLabel(notif["date"])
        date_label.setObjectName("NotifDate")
        left_layout.addWidget(icon_label)
        left_layout.addWidget(title_label)
        left_layout.addWidget(desc_label)
        left_layout.addWidget(date_label)

        # Right buttons
        right_layout = QHBoxLayout()
        right_layout.setSpacing(8)
        right_layout.addStretch()

        if notif["unread"]:
            mark_read_btn = QPushButton("Mark Read")
            mark_read_btn.setObjectName("MarkReadBtn")
            mark_read_btn.clicked.connect(lambda: self.mark_as_read(frame, notif))
            right_layout.addWidget(mark_read_btn)

        if notif["category"] == "payments" and notif["priority"] == "high":
            pay_now_btn = QPushButton("Pay Now")
            pay_now_btn.setObjectName("PayNowBtn")
            pay_now_btn.clicked.connect(lambda: self.show_payment_dialog(notif))
            right_layout.addWidget(pay_now_btn)
        else:
            view_details_btn = QPushButton("View Details")
            view_details_btn.setObjectName("ViewDetailsBtn")
            view_details_btn.clicked.connect(lambda: self.show_details_dialog(notif))
            right_layout.addWidget(view_details_btn)

        close_btn = QPushButton("×")
        close_btn.setObjectName("CloseBtn")
        close_btn.clicked.connect(lambda: self.remove_notification(frame, notif))
        right_layout.addWidget(close_btn)

        layout.addLayout(left_layout, stretch=1)
        layout.addLayout(right_layout)

        return frame

    def mark_all_read(self):
        for notif in self.notifications:
            notif["unread"] = False
        self.calculate_counts()
        self.update_ui_counts()
        self.refresh_notifications()

    def mark_as_read(self, frame, notif):
        notif["unread"] = False
        frame.setStyleSheet("")
        # Remove the Mark Read button
        mark_read_btn = frame.findChild(QPushButton, "MarkReadBtn")
        if mark_read_btn:
            mark_read_btn.deleteLater()
        self.calculate_counts()
        self.update_ui_counts()

    def remove_notification(self, frame, notif):
        self.notifications.remove(notif)
        frame.deleteLater()
        self.calculate_counts()
        self.update_ui_counts()
        self.refresh_notifications()

    def refresh_notifications(self):
        # Clear existing items
        for i in reversed(range(self.notif_layout.count())):
            widget = self.notif_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()
        # Re-add all notifications with updated state
        for notif in self.notifications:
            item_frame = self.create_notification_item(notif)
            self.notif_layout.addWidget(item_frame)
        self.notif_container.update()
        self.notif_layout.update()
        self.update()

    def update_ui_counts(self):
        self.unread_label.setText(f"{self.unread_count} unread")
        self.banner_title.setText(f"You have {self.urgent_count} urgent notifications")
        if self.urgent_count == 0:
            self.urgent_banner.hide()
        else:
            self.urgent_banner.show()
        # Update category counts
        self.findChild(QLabel, "CategoryCount_Urgent").setText(str(self.urgent_count))
        self.findChild(QLabel, "CategoryCount_Appointments").setText(str(self.appointments_count))
        self.findChild(QLabel, "CategoryCount_Payments").setText(str(self.payments_count))
        self.findChild(QLabel, "CategoryCount_Results").setText(str(self.results_count))

    def show_details_dialog(self, notif):
        dialog = QDialog(self)
        dialog.setObjectName("DetailsDialog")
        dialog.setWindowTitle(f"{notif['title']} Details")
        dialog.setModal(True)
        dialog.resize(400, 300)

        layout = QVBoxLayout(dialog)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel(notif["title"])
        title.setObjectName("DialogTitle")
        desc = QLabel(notif["description"])
        desc.setObjectName("DialogDesc")
        date = QLabel(f"Date: {notif['date']}")
        date.setObjectName("DialogDate")

        layout.addWidget(title)
        layout.addWidget(desc)
        layout.addWidget(date)

        # Category-specific content
        if notif["category"] == "appointments":
            details = QLabel("Full appointment info: Location - Chair 1, Doctor notes: Routine check.")
            details.setObjectName("DialogDetails")
            layout.addWidget(details)
        elif notif["category"] == "results":
            details = QLabel("View results: No issues detected. Next visit recommended in 6 months.")
            details.setObjectName("DialogDetails")
            layout.addWidget(details)

        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        button_box.rejected.connect(dialog.reject)
        layout.addWidget(button_box)

        dialog.exec()

    def show_payment_dialog(self, notif):
        dialog = QDialog(self)
        dialog.setObjectName("PaymentDialog")
        dialog.setWindowTitle("Make Payment")
        dialog.setModal(True)
        dialog.resize(400, 300)

        layout = QVBoxLayout(dialog)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel(f"Pay Now for {notif['title']}")
        title.setObjectName("DialogTitle")
        layout.addWidget(title)

        card_label = QLabel("Card: **** **** **** 1234 | Expiry: 12/26")
        layout.addWidget(card_label)

        process_btn = QPushButton("Process Payment")
        process_btn.setObjectName("ProcessPaymentBtn")
        process_btn.clicked.connect(lambda: self.process_dummy_payment(dialog, notif))
        layout.addWidget(process_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        dialog.exec()

    def process_dummy_payment(self, dialog, notif):
        success_dialog = QDialog(self)
        success_dialog.setObjectName("SuccessDialog")
        success_dialog.setWindowTitle("Payment Successful")
        success_dialog.setModal(True)

        success_layout = QVBoxLayout(success_dialog)
        success_layout.setSpacing(10)
        success_layout.setContentsMargins(20, 20, 20, 20)

        success_label = QLabel(f"Payment successful for {notif['title']}!\nTXN: {os.urandom(4).hex().upper()}")
        success_label.setObjectName("SuccessText")
        success_layout.addWidget(success_label, alignment=Qt.AlignmentFlag.AlignCenter)

        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(success_dialog.accept)
        success_layout.addWidget(ok_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        dialog.close()
        success_dialog.exec()

    def apply_styles(self):
        base_path = os.path.dirname(__file__)
        try:
            with open(os.path.join(base_path, "alerts.qss"), "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print("Failed to load alerts.qss:", e)