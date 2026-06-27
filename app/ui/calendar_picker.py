from PyQt5.QtCore import QDate
from PyQt5.QtWidgets import QCalendarWidget, QDialog, QVBoxLayout


class CalendarPicker(QDialog):
    def __init__(self, selected_date: str, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("选择日期")
        self.setModal(True)
        self.setFixedSize(300, 260)

        self.calendar = QCalendarWidget(self)
        self.calendar.setGridVisible(True)
        self.calendar.setSelectedDate(QDate.fromString(selected_date, "yyyy-MM-dd"))
        self.calendar.clicked.connect(self.accept)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.addWidget(self.calendar)

        self.setStyleSheet(
            """
            QDialog {
                background: #FFFDF8;
                font-family: "Microsoft YaHei";
            }
            QCalendarWidget QWidget {
                color: #3A3A3A;
            }
            QCalendarWidget QToolButton {
                background: #FFE6D5;
                border: 1px solid #F1C8B6;
                border-radius: 8px;
                padding: 4px 8px;
            }
            """
        )

    def selected_date(self) -> str:
        return self.calendar.selectedDate().toString("yyyy-MM-dd")
