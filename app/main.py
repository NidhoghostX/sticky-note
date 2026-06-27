import sys
from pathlib import Path

from PyQt5.QtWidgets import QApplication

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.core.task_service import TaskService
from app.storage.local_store import LocalStore
from app.ui.floating_button import FloatingButton
from app.ui.note_panel import NotePanel


class StickyNoteApp:
    def __init__(self) -> None:
        self.store = LocalStore()
        self.task_service = TaskService(self.store)
        self.floating_button = FloatingButton()
        self.note_panel = NotePanel(self.task_service)

        self.floating_button.clicked.connect(self.show_panel)
        self.floating_button.exit_requested.connect(self.quit)
        self.note_panel.minimized.connect(self.show_floating_button)

    def start(self) -> None:
        self.floating_button.position_at_screen_edge()
        self.floating_button.show()

    def show_panel(self) -> None:
        self.floating_button.hide()
        self.note_panel.refresh_tasks()
        self.note_panel.position_at_screen_edge()
        self.note_panel.show()
        self.note_panel.raise_()
        self.note_panel.activateWindow()

    def show_floating_button(self) -> None:
        self.note_panel.hide()
        self.floating_button.show()
        self.floating_button.raise_()

    def quit(self) -> None:
        self.note_panel.close()
        self.floating_button.close()
        QApplication.quit()


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("StickyNote")
    controller = StickyNoteApp()
    controller.start()
    return app.exec_()


if __name__ == "__main__":
    raise SystemExit(main())
