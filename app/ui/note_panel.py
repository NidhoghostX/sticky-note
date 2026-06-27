from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (
    QApplication,
    QAbstractItemView,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.core.task_service import TaskService
from app.ui.calendar_picker import CalendarPicker


class NotePanel(QWidget):
    minimized = pyqtSignal()

    def __init__(self, task_service: TaskService) -> None:
        super().__init__()
        self.task_service = task_service
        self.loading_tasks = False

        self.setFixedSize(320, 620)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Tool | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_StyledBackground)
        self.setObjectName("notePanel")

        self.title_label = QLabel("今日小便签")
        self.title_label.setObjectName("titleLabel")
        self.date_button = QPushButton(self.task_service.get_selected_date())
        self.date_button.setObjectName("dateButton")
        self.date_button.clicked.connect(self.open_calendar)

        self.minimize_button = QPushButton("-")
        self.minimize_button.setFixedSize(30, 30)
        self.minimize_button.clicked.connect(self.minimized.emit)

        title_row = QHBoxLayout()
        title_row.addWidget(self.title_label)
        title_row.addStretch()
        title_row.addWidget(self.minimize_button)

        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("添加一个小计划吧")
        self.input_box.returnPressed.connect(self.add_task)

        self.add_button = QPushButton("添加")
        self.add_button.clicked.connect(self.add_task)

        input_row = QHBoxLayout()
        input_row.addWidget(self.input_box)
        input_row.addWidget(self.add_button)

        self.task_list = QListWidget()
        self.task_list.setSelectionMode(QAbstractItemView.SingleSelection)
        self.task_list.itemChanged.connect(self.on_item_changed)

        self.empty_label = QLabel("今天还没有小任务")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setObjectName("emptyLabel")

        self.delete_button = QPushButton("删除选中事项")
        self.delete_button.clicked.connect(self.delete_selected_task)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)
        layout.addLayout(title_row)
        layout.addWidget(self.date_button)
        layout.addLayout(input_row)
        layout.addWidget(self.task_list, stretch=1)
        layout.addWidget(self.empty_label)
        layout.addWidget(self.delete_button)

        self.apply_style()
        self.refresh_tasks()

    def position_at_screen_edge(self) -> None:
        screen = QApplication.primaryScreen().availableGeometry()
        margin = 12
        x = screen.right() - self.width() - margin
        y = screen.top() + margin
        self.move(x, y)

    def add_task(self) -> None:
        title = self.input_box.text()
        try:
            self.task_service.add_task(title)
        except ValueError:
            self.input_box.setFocus()
            return
        self.input_box.clear()
        self.refresh_tasks()

    def open_calendar(self) -> None:
        picker = CalendarPicker(self.task_service.get_selected_date(), self)
        if picker.exec_() != CalendarPicker.Accepted:
            return
        self.task_service.set_selected_date(picker.selected_date())
        self.refresh_tasks()

    def refresh_tasks(self) -> None:
        self.loading_tasks = True
        selected_date = self.task_service.get_selected_date()
        self.date_button.setText(selected_date)
        self.task_list.clear()
        tasks = self.task_service.list_tasks()
        for task in tasks:
            title = task["title"]
            carried_from_date = task.get("_carried_from_date")
            if task.get("_is_carried") and carried_from_date:
                title = f"{title}\n创建日期: {carried_from_date}"
            item = QListWidgetItem(title)
            item.setData(Qt.UserRole, task["id"])
            item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
            item.setCheckState(Qt.Checked if task.get("completed") else Qt.Unchecked)
            if task.get("_is_carried") and carried_from_date:
                item.setToolTip(f"创建日期: {carried_from_date}")
            if task.get("completed"):
                item.setForeground(QColor("#9A9A9A"))
            elif task.get("_is_carried"):
                item.setForeground(QColor("#7A6E65"))
            self.task_list.addItem(item)
        self.empty_label.setText("这天还没有小任务")
        self.empty_label.setVisible(len(tasks) == 0)
        self.task_list.setVisible(len(tasks) > 0)
        self.loading_tasks = False

    def on_item_changed(self, item: QListWidgetItem) -> None:
        if self.loading_tasks:
            return
        task_id = item.data(Qt.UserRole)
        completed = item.checkState() == Qt.Checked
        try:
            self.task_service.complete_task(task_id, completed)
        except ValueError:
            return
        self.refresh_tasks()

    def delete_selected_task(self) -> None:
        item = self.task_list.currentItem()
        if item is None:
            return

        result = QMessageBox.question(
            self,
            "确认删除",
            "要删除这个事项吗？",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if result != QMessageBox.Yes:
            return

        self.task_service.delete_task(item.data(Qt.UserRole))
        self.refresh_tasks()

    def apply_style(self) -> None:
        self.setStyleSheet(
            """
            QWidget#notePanel {
                background: #FFFDF8;
                border: 1px solid #F0D8C8;
                border-radius: 16px;
                font-family: "Microsoft YaHei";
                color: #3A3A3A;
            }
            QLabel#titleLabel {
                font-size: 18px;
                font-weight: 700;
            }
            QLabel#emptyLabel {
                color: #9A8C82;
                padding: 24px;
            }
            QLineEdit {
                background: #FFFFFF;
                border: 1px solid #E8D7C8;
                border-radius: 10px;
                padding: 8px 10px;
                min-height: 20px;
            }
            QPushButton {
                background: #FFE6D5;
                border: 1px solid #F1C8B6;
                border-radius: 10px;
                padding: 8px 12px;
            }
            QPushButton:hover {
                background: #FFDCC4;
            }
            QPushButton#dateButton {
                background: #FFFFFF;
                color: #7B6C62;
                text-align: left;
                border: 1px solid #EFE0D4;
            }
            QListWidget {
                background: #FFFFFF;
                border: 1px solid #EFE0D4;
                border-radius: 12px;
                padding: 6px;
            }
            QListWidget::item {
                min-height: 42px;
                padding: 6px;
            }
            QListWidget::item:selected {
                background: #FFF1E6;
                color: #3A3A3A;
            }
            """
        )
