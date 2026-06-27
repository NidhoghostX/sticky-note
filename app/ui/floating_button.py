import sys
from pathlib import Path

from PyQt5.QtCore import QPoint, Qt, pyqtSignal
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QLabel, QMenu, QVBoxLayout, QWidget


def resource_path(relative_path: str) -> str:
    if hasattr(sys, "_MEIPASS"):
        return str(Path(sys._MEIPASS) / relative_path)
    return str(Path(__file__).resolve().parents[2] / relative_path)


class FloatingButton(QWidget):
    clicked = pyqtSignal()
    exit_requested = pyqtSignal()
    DRAG_THRESHOLD = 6

    def __init__(self) -> None:
        super().__init__()
        self.drag_offset = QPoint()
        self.press_global_position = QPoint()
        self.is_dragging = False
        self.setFixedSize(64, 64)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Tool | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setCursor(Qt.PointingHandCursor)

        self.icon_label = QLabel(self)
        self.icon_label.setAlignment(Qt.AlignCenter)
        self.icon_label.setObjectName("floatingIcon")
        self.set_icon("app/resources/icons/note_icon.png")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.icon_label)

        self.setStyleSheet(
            """
            QLabel#floatingIcon {
                background: transparent;
            }
            """
        )

    def set_icon(self, relative_path: str) -> None:
        pixmap = QPixmap(resource_path(relative_path))
        if pixmap.isNull():
            self.icon_label.setText("便签")
            self.icon_label.setStyleSheet('color: #5A4B4B; font-family: "Microsoft YaHei"; font-size: 14px;')
            return
        self.icon_label.setPixmap(
            pixmap.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        )

    def position_at_screen_edge(self) -> None:
        screen = QApplication.primaryScreen().availableGeometry()
        margin = 12
        x = screen.right() - self.width() - margin
        y = screen.top() + int(screen.height() * 0.35)
        self.move(x, y)

    def enterEvent(self, event) -> None:
        self.setWindowOpacity(0.94)
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        self.setWindowOpacity(1.0)
        super().leaveEvent(event)

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.LeftButton:
            self.press_global_position = event.globalPos()
            self.drag_offset = event.globalPos() - self.frameGeometry().topLeft()
            self.is_dragging = False
            event.accept()

    def mouseMoveEvent(self, event) -> None:
        if event.buttons() & Qt.LeftButton:
            moved_distance = (event.globalPos() - self.press_global_position).manhattanLength()
            if moved_distance >= self.DRAG_THRESHOLD:
                self.is_dragging = True
                self.move(event.globalPos() - self.drag_offset)
            event.accept()

    def mouseReleaseEvent(self, event) -> None:
        if event.button() == Qt.LeftButton and not self.is_dragging:
            self.clicked.emit()
        self.is_dragging = False
        event.accept()

    def contextMenuEvent(self, event) -> None:
        menu = QMenu(self)
        expand_action = menu.addAction("展开")
        exit_action = menu.addAction("退出")

        selected_action = menu.exec_(event.globalPos())
        if selected_action == expand_action:
            self.clicked.emit()
        elif selected_action == exit_action:
            self.exit_requested.emit()
        event.accept()
