import os
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QFrame, QPushButton,
    QHBoxLayout, QScrollArea, QSizePolicy, QDialog,
    QGridLayout, QDialogButtonBox, QCheckBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QPixmap


class Bill(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("BillPage")

        # Scroll container for content (no header, as it's global now)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QWidget()
        scroll.setWidget(container)
        main_layout = QVBoxLayout(container)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Page title
        title = QLabel("Dental Bills & Payments")
        title.setObjectName("PageTitle")
        subtitle = QLabel("View your dental bills and payment history")
        subtitle.setObjectName("PageSubtitle")
        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Summary Cards Row
        summary_layout = QHBoxLayout()
        summary_layout.setSpacing(16)
        self.total_bills_card = self.create_summary_card("$1,640", "All time", "Total Bills", "📄")
        self.paid_card = self.create_summary_card("$900", "2 bills paid", "Paid Amount", "$")
        self.outstanding_card = self.create_summary_card("$740", "3 bills pending", "Outstanding", "🚨")
        summary_layout.addWidget(self.total_bills_card)
        summary_layout.addWidget(self.paid_card)
        summary_layout.addWidget(self.outstanding_card)
        main_layout.addLayout(summary_layout)

        # Outstanding Bills Section
        outstanding_card = self.create_card("🔔 Outstanding Bills", "Bills that require payment")
        outstanding_container = QWidget()
        outstanding_layout = QVBoxLayout(outstanding_container)
        outstanding_layout.setSpacing(12)
        outstanding_layout.setContentsMargins(0, 10, 0, 0)
        self.outstanding_bills = [
            {"procedure": "Root Canal Therapy", "doctor": "Dr. Sarah Brown", "service_date": "1/10/2024", "due_date": "2/10/2024", "amount": "$450", "status": "unpaid", "description": "Endodontic procedure for tooth #12."},
            {"procedure": "Tooth Extraction", "doctor": "Dr. James Johnson", "service_date": "1/8/2024", "due_date": "2/8/2024", "amount": "$200", "status": "unpaid", "description": "Extraction of wisdom tooth."},
            {"procedure": "Dental Checkup", "doctor": "Dr. David Chen", "service_date": "12/20/2023", "due_date": "1/20/2024", "amount": "$90", "status": "overdue", "description": "Routine dental examination with X-rays and oral cancer screening."}
        ]
        for bill in self.outstanding_bills:
            item_frame = self.add_bill_item(bill, is_outstanding=True)
            outstanding_layout.addWidget(item_frame)
        outstanding_card.layout().addWidget(outstanding_container)
        main_layout.addWidget(outstanding_card)

        # Payment History Section
        history_card = self.create_card("💵 Payment History", "Your completed payments")
        history_container = QWidget()
        history_layout = QVBoxLayout(history_container)
        history_layout.setSpacing(12)
        history_layout.setContentsMargins(0, 10, 0, 0)
        self.paid_bills = [
            {"procedure": "Dental Cleaning", "doctor": "Dr. Gigi Smith", "service_date": "1/15/2024", "paid_date": "1/16/2024", "amount": "$150", "status": "paid"},
            {"procedure": "Crown Placement", "doctor": "Dr. Maria Wilson", "service_date": "1/5/2024", "paid_date": "1/6/2024", "amount": "$750", "status": "paid"}
        ]
        for bill in self.paid_bills:
            item_frame = self.add_bill_item(bill, is_outstanding=False)
            history_layout.addWidget(item_frame)
        history_card.layout().addWidget(history_container)
        main_layout.addWidget(history_card)

        # Payment Methods Section
        methods_card = self.create_card("💳 Payment Methods", "We accept various payment options for your convenience")
        methods_layout = QHBoxLayout()
        methods_layout.setSpacing(12)
        methods = [
            ("Credit Card", "💳"),
            ("Debit Card", "💳"),
            ("Bank Transfer", "$"),
            ("Insurance", "📋")
        ]
        for label, icon in methods:
            method_btn = QPushButton(f"{icon} {label}")
            method_btn.setObjectName("PaymentMethodBtn")
            methods_layout.addWidget(method_btn)
        methods_card.layout().addLayout(methods_layout)
        main_layout.addWidget(methods_card)

        # Root
        root_layout = QVBoxLayout(self)
        root_layout.addWidget(scroll)

        # Load styles
        self.apply_styles()

    def create_summary_card(self, amount, subtitle, title, icon):
        card = QFrame()
        card.setObjectName("SummaryCard")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 16, 20, 16)

        icon_label = QLabel(icon)
        icon_label.setObjectName("SummaryIcon")
        layout.addWidget(icon_label, alignment=Qt.AlignmentFlag.AlignCenter)

        title_label = QLabel(title)
        title_label.setObjectName("SummaryTitle")
        layout.addWidget(title_label, alignment=Qt.AlignmentFlag.AlignCenter)

        amount_label = QLabel(amount)
        amount_label.setObjectName("SummaryAmount")
        layout.addWidget(amount_label, alignment=Qt.AlignmentFlag.AlignCenter)

        subtitle_label = QLabel(subtitle)
        subtitle_label.setObjectName("SummarySubtitle")
        layout.addWidget(subtitle_label, alignment=Qt.AlignmentFlag.AlignCenter)

        return card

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

    def add_bill_item(self, bill, is_outstanding):
        frame = QFrame()
        frame.setObjectName("BillItem")
        frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        layout = QHBoxLayout(frame)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(16)

        # Left status bar (colored based on status)
        status_bar = QFrame()
        status_bar.setObjectName(f"StatusBar_{bill['status'].capitalize()}")
        status_bar.setFixedWidth(6)
        status_bar.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)

        # Info section
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)
        info_layout.setContentsMargins(12, 0, 0, 0)
        lbl_procedure = QLabel(bill['procedure'])
        lbl_procedure.setObjectName("BillTitle")
        lbl_doctor = QLabel(bill['doctor'])
        lbl_doctor.setObjectName("BillDoctor")
        if is_outstanding:
            dates = QLabel(f"Service: {bill['service_date']} | Due: {bill['due_date']}")
        else:
            dates = QLabel(f"Service: {bill['service_date']} | Paid: {bill['paid_date']}")
        dates.setObjectName("BillDates")
        info_layout.addWidget(lbl_procedure)
        info_layout.addWidget(lbl_doctor)
        info_layout.addWidget(dates)

        # Right section: VBox for amount, status, and buttons - aligned right for "corner" feel
        right_layout = QVBoxLayout()
        right_layout.setSpacing(6)
        right_layout.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignTop)  # ↑ Right-align entire right section
        right_layout.setContentsMargins(0, 0, 8, 0)  # ↑ Small right margin for "corner" snugness

        lbl_amount = QLabel(bill['amount'])
        lbl_amount.setObjectName("BillAmount")
        lbl_amount.setAlignment(Qt.AlignmentFlag.AlignRight)  # ↑ Explicit right-align for amount

        lbl_status = QLabel(bill['status'].capitalize())
        lbl_status.setObjectName(f"BillStatus_{bill['status'].capitalize()}")
        lbl_status.setAlignment(Qt.AlignmentFlag.AlignRight)  # ↑ Right-align status badge

        # Add status for ALL items
        right_layout.addWidget(lbl_status)

        # Buttons row: Add stretch to push buttons to right "corner"
        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)
        btn_row.addStretch(1)  # ↑ Stretch pushes buttons to the right edge
        if is_outstanding:
            btn_view = QPushButton("View")
            btn_view.setObjectName("ViewBtn")
            btn_view.clicked.connect(lambda: self.show_bill_details(bill))
            btn_pay = QPushButton("Pay Now")
            btn_pay.setObjectName("PayNowBtn")
            btn_pay.clicked.connect(lambda: self.show_payment_dialog(bill))
            btn_row.addWidget(btn_view)
            btn_row.addWidget(btn_pay)
        else:
            btn_receipt = QPushButton("Receipt")
            btn_receipt.setObjectName("ReceiptBtn")
            btn_receipt.clicked.connect(lambda: self.show_receipt_details(bill))
            btn_row.addWidget(btn_receipt)

        right_layout.addWidget(lbl_amount)
        right_layout.addLayout(btn_row)

        layout.addWidget(status_bar)
        layout.addLayout(info_layout, stretch=1)
        layout.addLayout(right_layout)

        frame.adjustSize()
        frame.setMinimumHeight(90)

        return frame


    def show_bill_details(self, bill):
        dialog = QDialog(self)
        dialog.setObjectName("BillDetailsDialog")
        dialog.setWindowTitle("Bill Details")
        dialog.setModal(True)
        dialog.resize(500, 400)

        layout = QVBoxLayout(dialog)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title and subtitle
        title = QLabel("Bill Details")
        title.setObjectName("DialogTitle")
        subtitle = QLabel("Complete bill information and payment options")
        subtitle.setObjectName("DialogSubtitle")
        layout.addWidget(title)
        layout.addWidget(subtitle)

        # Grid for details
        grid = QGridLayout()
        grid.setColumnStretch(1, 1)
        grid.setSpacing(8)

        labels = [
            ("Service", bill['procedure']),
            ("Doctor", bill['doctor']),
            ("Service Date", bill['service_date']),
            ("Due Date", bill['due_date']),
            ("Amount", bill['amount']),
            ("Status", bill['status'].capitalize())
        ]
        for row, (key, value) in enumerate(labels):
            key_label = QLabel(key)
            key_label.setObjectName("DetailKey")
            value_label = QLabel(value)
            value_label.setObjectName("DetailValue")
            if key == "Status":
                value_label.setObjectName(f"BillStatus_{bill['status'].capitalize()}")
            grid.addWidget(key_label, row, 0)
            grid.addWidget(value_label, row, 1)

        layout.addLayout(grid)

        # Description
        desc_title = QLabel("Description")
        desc_title.setObjectName("DetailKey")
        desc_value = QLabel(bill['description'])
        desc_value.setObjectName("DescriptionValue")
        desc_value.setWordWrap(True)
        layout.addWidget(desc_title)
        layout.addWidget(desc_value)

        # Pay Now button
        pay_btn = QPushButton(f"Pay Now - {bill['amount']}")
        pay_btn.setObjectName("PayNowDialogBtn")
        pay_btn.clicked.connect(lambda: self.show_payment_dialog(bill))
        layout.addWidget(pay_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        # Close button
        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        button_box.rejected.connect(dialog.reject)
        layout.addWidget(button_box)

        dialog.exec()

    def show_payment_dialog(self, bill):
        dialog = QDialog(self)
        dialog.setObjectName("PaymentDialog")
        dialog.setWindowTitle("Make Payment")
        dialog.setModal(True)
        dialog.resize(400, 300)

        layout = QVBoxLayout(dialog)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title
        title = QLabel(f"Pay {bill['amount']} for {bill['procedure']}")
        title.setObjectName("DialogTitle")
        layout.addWidget(title)

        # Dummy form fields
        self.card_number = QLabel("Card Number: **** **** **** 1234")  # Dummy
        self.expiry = QLabel("Expiry: 12/26")
        self.cvv = QLabel("CVV: ***")
        layout.addWidget(self.card_number)
        layout.addWidget(self.expiry)
        layout.addWidget(self.cvv)

        # Checkbox for save card (dummy)
        save_card = QCheckBox("Save this card for future payments")
        save_card.setObjectName("SaveCardCheckbox")
        layout.addWidget(save_card)

        # Process button
        process_btn = QPushButton(f"Process Payment - {bill['amount']}")
        process_btn.setObjectName("ProcessPaymentBtn")
        process_btn.clicked.connect(lambda: self.process_dummy_payment(dialog, bill))
        layout.addWidget(process_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        dialog.exec()

    def process_dummy_payment(self, dialog, bill):
        success_dialog = QDialog(self)
        success_dialog.setObjectName("SuccessDialog")
        success_dialog.setWindowTitle("Payment Successful")
        success_dialog.setModal(True)

        success_layout = QVBoxLayout(success_dialog)
        success_layout.setSpacing(10)
        success_layout.setContentsMargins(20, 20, 20, 20)

        success_label = QLabel(f"Payment of {bill['amount']} successful!\nTransaction ID: TXN-{os.urandom(4).hex().upper()}\nReceipt emailed to your account.")
        success_label.setObjectName("SuccessText")
        success_layout.addWidget(success_label, alignment=Qt.AlignmentFlag.AlignCenter)

        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(success_dialog.accept)
        success_layout.addWidget(ok_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        dialog.close()
        success_dialog.exec()

    def show_receipt_details(self, bill):
        dialog = QDialog(self)
        dialog.setObjectName("ReceiptDialog")
        dialog.setWindowTitle("Receipt Details")
        dialog.setModal(True)
        dialog.resize(400, 350)

        layout = QVBoxLayout(dialog)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title
        title = QLabel(f"Receipt for {bill['procedure']}")
        title.setObjectName("DialogTitle")
        layout.addWidget(title)

        # Receipt info grid
        grid = QGridLayout()
        grid.setSpacing(8)

        receipt_info = [
            ("Transaction ID", f"TXN-{os.urandom(4).hex().upper()}"),
            ("Service", bill['procedure']),
            ("Doctor", bill['doctor']),
            ("Service Date", bill['service_date']),
            ("Paid Date", bill['paid_date']),
            ("Amount", bill['amount']),
            ("Payment Method", "Credit Card ****1234"),
            ("Status", "Paid")
        ]
        for row, (key, value) in enumerate(receipt_info):
            key_label = QLabel(key)
            key_label.setObjectName("ReceiptKey")
            value_label = QLabel(value)
            value_label.setObjectName("ReceiptValue")
            grid.addWidget(key_label, row, 0)
            grid.addWidget(value_label, row, 1)

        layout.addLayout(grid)

        # Download button (dummy)
        download_btn = QPushButton("Download PDF")
        download_btn.setObjectName("DownloadBtn")
        download_btn.clicked.connect(lambda: self.dummy_download(dialog))
        layout.addWidget(download_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        # Close button
        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        button_box.rejected.connect(dialog.reject)
        layout.addWidget(button_box)

        dialog.exec()

    def dummy_download(self, dialog):
        # Dummy action - just close and show message
        dialog.close()
        # In real app, trigger PDF download

    def apply_styles(self):
        base_path = os.path.dirname(__file__)
        try:
            with open(os.path.join(base_path, "bill.qss"), "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print("Failed to load bill.qss:", e)