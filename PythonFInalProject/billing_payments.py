
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QHBoxLayout, QFrame, QPushButton, QDialog, QLineEdit, QComboBox, QTableWidget, QTableWidgetItem, QHeaderView, QDateEdit
)
from PyQt6.QtCore import Qt, QDate

class CreateBillDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Create New Bill")
        self.setMinimumWidth(420)
        self.setObjectName("createBillDialog")
        with open("styles/billing_payments_style.qss", "r") as f:
            self.setStyleSheet(f.read())
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(24, 24, 24, 24)
        title = QLabel("Create New Bill")
        title.setObjectName("createBillTitle")
        layout.addWidget(title)
        subtitle = QLabel("Generate a bill for a patient service")
        subtitle.setObjectName("createBillSubtitle")
        layout.addWidget(subtitle)
        self.patient_input = QLineEdit()
        self.patient_input.setPlaceholderText("Enter patient name")
        layout.addWidget(self.patient_input)
        self.service_input = QComboBox()
        self.service_input.addItems(["Dental Cleaning", "Root Canal", "Tooth Extraction", "Crown Placement", "Dental Checkup"])
        layout.addWidget(self.service_input)
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("0.00")
        layout.addWidget(self.amount_input)
        self.desc_input = QLineEdit()
        self.desc_input.setPlaceholderText("Service description")
        layout.addWidget(self.desc_input)
        self.due_date_input = QDateEdit()
        self.due_date_input.setDisplayFormat("MM/dd/yyyy")
        self.due_date_input.setDate(QDate.currentDate())
        layout.addWidget(self.due_date_input)
        self.create_btn = QPushButton("Create Bill")
        self.create_btn.setObjectName("createBillSubmitBtn")
        self.create_btn.clicked.connect(self.accept)
        layout.addWidget(self.create_btn)
    def get_data(self):
        return {
            "patient": self.patient_input.text(),
            "service": self.service_input.currentText(),
            "amount": self.amount_input.text(),
            "desc": self.desc_input.text(),
            "due_date": self.due_date_input.date().toString("MM/dd/yyyy"),
        }

class BillingPaymentsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        with open("styles/billing_payments_style.qss", "r") as f:
            self.setStyleSheet(f.read())
        self.bills = [
            {"patient": "John Doe", "service": "Dental Cleaning", "amount": 150, "date": "1/15/2024", "due": "2/15/2024", "status": "paid"},
            {"patient": "Jane Smith", "service": "Root Canal", "amount": 450, "date": "1/10/2024", "due": "2/10/2024", "status": "unpaid"},
            {"patient": "Mike Johnson", "service": "Tooth Extraction", "amount": 200, "date": "1/8/2024", "due": "2/8/2024", "status": "unpaid"},
            {"patient": "Sarah Wilson", "service": "Crown Placement", "amount": 750, "date": "1/5/2024", "due": "2/5/2024", "status": "paid"},
            {"patient": "Emma Davis", "service": "Dental Checkup", "amount": 90, "date": "1/3/2024", "due": "2/3/2024", "status": "overdue"}
        ]
        self.init_ui()
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 24, 40, 24)
        layout.setSpacing(18)
        # Title and subtitle
        title = QLabel("Dental Services Billing")
        title.setObjectName("billingTitle")
        layout.addWidget(title)
        subtitle = QLabel("Manage patient dental bills and payment tracking")
        subtitle.setObjectName("billingSubtitle")
        layout.addWidget(subtitle)
        # Create Bill Button
        create_btn = QPushButton("+ Create Bill")
        create_btn.setObjectName("createBillBtn")
        create_btn.clicked.connect(self.open_create_bill)
        layout.addWidget(create_btn, alignment=Qt.AlignmentFlag.AlignRight)
        # Summary Cards
        summary_row = QHBoxLayout()
        total_revenue = sum(b["amount"] for b in self.bills if b["status"] == "paid")
        pending = sum(b["amount"] for b in self.bills if b["status"] == "unpaid")
        overdue = sum(b["amount"] for b in self.bills if b["status"] == "overdue")
        # Total Revenue
        card1 = self.make_summary_card("Total Revenue", "$", total_revenue, "green", "Paid bills this month")
        summary_row.addWidget(card1)
        # Pending
        card2 = self.make_summary_card("Pending Amount", "\U0001F4C4", pending, "orange", "Awaiting payment")
        summary_row.addWidget(card2)
        # Overdue
        card3 = self.make_summary_card("Overdue Amount", "\U0001F4C5", overdue, "red", "Past due date")
        summary_row.addWidget(card3)
        layout.addLayout(summary_row)
        # Bills Table Card
        table_card = QFrame()
        table_card.setObjectName("billsTableCard")
        table_layout = QVBoxLayout(table_card)
        table_layout.setSpacing(8)
        table_title = QLabel("All Bills")
        table_title.setStyleSheet("font-size: 20px; font-weight: bold;")
        table_layout.addWidget(table_title)
        table_sub = QLabel("Complete list of patient bills and payment status")
        table_sub.setStyleSheet("color: #888; font-size: 15px;")
        table_layout.addWidget(table_sub)
        # Table header
        header_row = QHBoxLayout()
        for h in ["Patient", "Service", "Amount", "Date", "Due Date", "Status", "Actions"]:
            lbl = QLabel(h)
            lbl.setObjectName("billsTableHeader")
            header_row.addWidget(lbl)
        table_layout.addLayout(header_row)
        # Table rows
        self.bill_rows = []
        for i, bill in enumerate(self.bills):
            row = self.make_bill_row(i, bill)
            table_layout.addLayout(row)
            self.bill_rows.append(row)
        layout.addWidget(table_card)
        layout.addStretch()
    def make_summary_card(self, label, icon, value, color, sublabel):
        card = QFrame()
        card.setObjectName("summaryCard")
        card.setProperty("class", color)
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(2)
        icon_lbl = QLabel(icon)
        icon_lbl.setObjectName("summaryIcon")
        card_layout.addWidget(icon_lbl, alignment=Qt.AlignmentFlag.AlignLeft)
        value_row = QHBoxLayout()
        if label == "Total Revenue":
            dollar_lbl = QLabel("$")
            dollar_lbl.setObjectName("summaryDollar")
            value_row.addWidget(dollar_lbl)
        value_lbl = QLabel(f"{value}")
        value_lbl.setObjectName(f"summaryValue {color}")
        value_row.addWidget(value_lbl)
        value_row.addStretch()
        card_layout.addLayout(value_row)
        label_lbl = QLabel(label)
        label_lbl.setObjectName("summaryLabel")
        card_layout.addWidget(label_lbl, alignment=Qt.AlignmentFlag.AlignLeft)
        sub_lbl = QLabel(sublabel)
        sub_lbl.setStyleSheet("color: #888; font-size: 14px;")
        card_layout.addWidget(sub_lbl, alignment=Qt.AlignmentFlag.AlignLeft)
        return card
    def make_bill_row(self, idx, bill):
        row = QHBoxLayout()
        row.setSpacing(0)
        row.setContentsMargins(0, 0, 0, 0)
        row.addWidget(QLabel(bill["patient"]))
        row.addWidget(QLabel(bill["service"]))
        row.addWidget(QLabel(f"${bill['amount']}"))
        row.addWidget(QLabel(bill["date"]))
        row.addWidget(QLabel(bill["due"]))
        status_lbl = QLabel(bill["status"])
        if bill["status"] == "paid":
            status_lbl.setObjectName("statusPaid")
        elif bill["status"] == "unpaid":
            status_lbl.setObjectName("statusUnpaid")
        else:
            status_lbl.setObjectName("statusOverdue")
        row.addWidget(status_lbl)
        mark_btn = QPushButton("Mark Paid")
        mark_btn.setObjectName("markPaidBtn")
        mark_btn.setEnabled(bill["status"] != "paid")
        mark_btn.clicked.connect(lambda checked, i=idx: self.mark_as_paid(i))
        row.addWidget(mark_btn)
        return row
    def refresh_bills(self):
        # Remove all old rows and re-add
        for row in self.bill_rows:
            for i in reversed(range(row.count())):
                widget = row.itemAt(i).widget()
                if widget:
                    widget.setParent(None)
        self.bill_rows.clear()
        # Rebuild rows
        table_card = self.findChild(QFrame, "billsTableCard")
        table_layout = table_card.layout()
        # Remove all rows after header (header is at index 2)
        while table_layout.count() > 3:
            item = table_layout.takeAt(3)
            if item.layout():
                for i in reversed(range(item.layout().count())):
                    widget = item.layout().itemAt(i).widget()
                    if widget:
                        widget.setParent(None)
            elif item.widget():
                item.widget().setParent(None)
        for i, bill in enumerate(self.bills):
            row = self.make_bill_row(i, bill)
            table_layout.addLayout(row)
            self.bill_rows.append(row)
    def open_create_bill(self):
        dlg = CreateBillDialog(self)
        if dlg.exec():
            data = dlg.get_data()
            if data["patient"] and data["service"] and data["amount"]:
                self.bills.append({
                    "patient": data["patient"],
                    "service": data["service"],
                    "amount": float(data["amount"]),
                    "date": QDate.currentDate().toString("M/d/yyyy"),
                    "due": data["due_date"],
                    "status": "unpaid"
                })
                self.refresh_bills()
    def mark_as_paid(self, idx):
        self.bills[idx]["status"] = "paid"
        self.refresh_bills()
