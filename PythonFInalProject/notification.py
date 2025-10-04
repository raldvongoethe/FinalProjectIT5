from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QFrame, QPushButton, QMessageBox, QScrollArea
from PyQt6.QtCore import Qt, QDateTime

class NotificationPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        with open("styles/notification.qss", "r") as f:
            self.setStyleSheet(f.read())
        self.notifications = [
            {"type": "high", "title": "Overdue Payment Alert", "desc": "Emma Davis has an overdue payment of $90 (Due: Jan 3)", "time": "1/16/2024, 9:00:00 AM", "read": False},
            {"type": "medium", "title": "Upcoming Appointment Reminder", "desc": "Mike Johnson has an appointment tomorrow at 2:00 PM", "time": "1/16/2024, 2:00:00 PM", "read": False},
            {"type": "low", "title": "Appointment Cancellation", "desc": "Sarah Wilson cancelled her appointment for Jan 20", "time": "1/15/2024, 4:30:00 PM", "read": True},
            {"type": "appointment", "title": "Appointment Confirmed", "desc": "Jane Smith's appointment confirmed for Jan 18", "time": "1/15/2024, 10:00:00 AM", "read": True},
            {"type": "payment", "title": "Payment Received", "desc": "Payment of $150 received from John Doe", "time": "1/15/2024, 11:00:00 AM", "read": True}
        ]
        self.init_ui()
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 24, 40, 24)
        layout.setSpacing(18)
        title = QLabel("Notifications")
        title.setObjectName("notificationTitle")
        layout.addWidget(title)
        subtitle = QLabel("System alerts and important updates")
        subtitle.setObjectName("notificationSubtitle")
        layout.addWidget(subtitle)
        # Summary cards row
        summary_row = QHBoxLayout()
        summary_row.setSpacing(24)
        summary_row.setContentsMargins(0, 0, 0, 0)
        high_count = sum(1 for n in self.notifications if n['type'] == 'high' and not n['read'])
        med_count = sum(1 for n in self.notifications if n['type'] == 'medium' and not n['read'])
        appt_count = sum(1 for n in self.notifications if n['type'] == 'appointment' and not n['read'])
        pay_count = sum(1 for n in self.notifications if n['type'] == 'payment' and not n['read'])
        # High Priority
        high_card = self.make_summary_card('High Priority', high_count, '\u26A0', 'red')
        summary_row.addWidget(high_card)
        # Medium Priority
        med_card = self.make_summary_card('Medium Priority', med_count, '\U0001F552', 'orange')
        summary_row.addWidget(med_card)
        # Appointments
        appt_card = self.make_summary_card('Appointments', appt_count, '\U0001F4C5', 'blue')
        summary_row.addWidget(appt_card)
        # Payments
        pay_card = self.make_summary_card('Payments', pay_count, '$', 'green')
        summary_row.addWidget(pay_card)
        layout.addLayout(summary_row)
        # All Notifications section
        notif_card = QFrame()
        notif_card.setObjectName("notificationCard")
        notif_layout = QVBoxLayout(notif_card)
        notif_layout.setSpacing(10)
        notif_title = QLabel("\U0001F514 All Notifications")
        notif_title.setStyleSheet("font-size: 20px; font-weight: bold;")
        notif_layout.addWidget(notif_title)
        notif_sub = QLabel("Recent system alerts and updates")
        notif_sub.setStyleSheet("color: #888; font-size: 15px;")
        notif_layout.addWidget(notif_sub)
        # Add scroll area for notifications
        notif_scroll = QScrollArea()
        notif_scroll.setWidgetResizable(True)
        notif_scroll.setStyleSheet("border: none;")
        notif_scroll_widget = QWidget()
        notif_scroll_layout = QVBoxLayout(notif_scroll_widget)
        notif_scroll_layout.setSpacing(10)
        notif_scroll_layout.setContentsMargins(0, 0, 0, 0)
        self.cards = []
        for i, notif in enumerate(self.notifications):
            card = self.make_notification_card(i, notif)
            notif_scroll_layout.addWidget(card)
            self.cards.append(card)
        notif_scroll_widget.setLayout(notif_scroll_layout)
        notif_scroll.setWidget(notif_scroll_widget)
        notif_layout.addWidget(notif_scroll)
        layout.addWidget(notif_card)
        layout.addStretch()
    def make_summary_card(self, label, value, icon, color):
        card = QFrame()
        card.setObjectName("notifSummaryCard")
        card.setStyleSheet(f"background: #fff; border-radius: 12px; box-shadow: 0 2px 8px rgba(33,150,243,0.08); border-left: 6px solid {color}; border: 1px solid #e3f2fd;")
        card.setMinimumWidth(220)
        card.setMaximumWidth(260)
        card.setMinimumHeight(90)
        card.setMaximumHeight(110)
        card_layout = QHBoxLayout(card)
        card_layout.setSpacing(8)
        card_layout.setContentsMargins(18, 10, 18, 10)
        title_lbl = QLabel(label)
        title_lbl.setObjectName("notifSummaryTitle")
        card_layout.addWidget(title_lbl)
        card_layout.addStretch()
        icon_lbl = QLabel(icon)
        icon_lbl.setObjectName("notifSummaryIcon")
        icon_lbl.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        card_layout.addWidget(icon_lbl)
        value_lbl = QLabel(str(value))
        value_lbl.setObjectName(f"notifSummaryValue {color}")
        value_lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
        value_lbl.setStyleSheet(f"font-size: 28px; color: {color}; font-weight: bold;")
        card_layout.addWidget(value_lbl)
        return card
    def make_notification_card(self, idx, notif):
        card = QFrame()
        card.setObjectName("notificationCard")
        card.setStyleSheet('background: #fff; border-radius: 10px;')
        card_layout = QHBoxLayout(card)
        card_layout.setSpacing(18)
        card_layout.setContentsMargins(18, 10, 18, 10)
        # Icon
        if notif['type'] == 'high':
            icon = QLabel('\u26A0')
            icon.setStyleSheet('color: #e53935; font-size: 22px;')
        elif notif['type'] == 'medium':
            icon = QLabel('\U0001F552')
            icon.setStyleSheet('color: #fb8c00; font-size: 22px;')
        elif notif['type'] == 'appointment':
            icon = QLabel('\U0001F4C5')
            icon.setStyleSheet('color: #1976d2; font-size: 22px;')
        elif notif['type'] == 'payment':
            icon = QLabel('$')
            icon.setStyleSheet('color: #00d26a; font-size: 22px;')
        else:
            icon = QLabel('')
        icon.setAlignment(Qt.AlignmentFlag.AlignTop)
        card_layout.addWidget(icon)
        # Main content
        content_col = QVBoxLayout()
        content_col.setSpacing(2)
        # Title row
        title_row = QHBoxLayout()
        title_lbl = QLabel(notif['title'])
        title_lbl.setStyleSheet('font-size: 16px; font-weight: bold;')
        title_row.addWidget(title_lbl)
        # Priority badge
        if notif['type'] in ['high', 'medium', 'low']:
            badge = QLabel(notif['type'])
            badge.setStyleSheet(f"background: {'#e53935' if notif['type']=='high' else '#fb8c00' if notif['type']=='medium' else '#00d26a'}; color: #fff; border-radius: 8px; padding: 2px 12px; font-size: 13px; margin-left: 8px;")
            title_row.addWidget(badge)
        # Unread dot
        if not notif['read']:
            dot = QLabel('\u2022')
            dot.setStyleSheet('color: #1976d2; font-size: 18px; margin-left: 8px;')
            title_row.addWidget(dot)
        title_row.addStretch()
        content_col.addLayout(title_row)
        desc_lbl = QLabel(notif['desc'])
        desc_lbl.setStyleSheet('font-size: 15px; color: #444;')
        desc_lbl.setWordWrap(True)
        content_col.addWidget(desc_lbl)
        time_lbl = QLabel(notif['time'])
        time_lbl.setObjectName('notifTime')
        content_col.addWidget(time_lbl)
        card_layout.addLayout(content_col)
        # Mark as Read/Unread
        if notif['read']:
            mark_btn = QPushButton('Mark Unread')
            mark_btn.setObjectName('markUnreadBtn')
            mark_btn.clicked.connect(lambda checked, i=idx: self.mark_unread(i))
        else:
            mark_btn = QPushButton('Mark Read')
            mark_btn.setObjectName('markReadBtn')
            mark_btn.clicked.connect(lambda checked, i=idx: self.mark_read(i))
        card_layout.addWidget(mark_btn)
        # Delete
        del_btn = QPushButton('Delete')
        del_btn.setObjectName('deleteBtn')
        del_btn.clicked.connect(lambda checked, i=idx: self.delete_notification(i))
        card_layout.addWidget(del_btn)
        return card
    def refresh(self):
        for card in self.cards:
            card.setParent(None)
        self.cards.clear()
        layout = self.layout()
        notif_card = layout.itemAt(4).widget()
        notif_layout = notif_card.layout()
        # Remove all notification cards
        while notif_layout.count() > 2:
            item = notif_layout.takeAt(2)
            if item.widget():
                item.widget().setParent(None)
        for i, notif in enumerate(self.notifications):
            card = self.make_notification_card(i, notif)
            notif_layout.addWidget(card)
            self.cards.append(card)
    def mark_read(self, idx):
        self.notifications[idx]['read'] = True
        self.refresh()
    def mark_unread(self, idx):
        self.notifications[idx]['read'] = False
        self.refresh()
    def delete_notification(self, idx):
        del self.notifications[idx]
        self.refresh()