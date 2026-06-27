import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from PyQt5.QtWidgets import QApplication
from app.core.task_service import TaskService
from app.storage.local_store import LocalStore
from app.ui.note_panel import NotePanel


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("StickyNote")

    store = LocalStore()
    # Clear any existing data to get a clean panel
    store.save(store.default_data())
    service = TaskService(store)

    # Add sample tasks
    service.add_task("VS Code 或其他 IDE 配置完成")
    service.add_task("Git 仓库初始化完成")
    service.add_task("项目目录结构建立完成")
    task = service.add_task("Python 能运行一个最小仿真")
    service.complete_task(task["id"], True)
    service.add_task("能生成一份简单 CSV")
    service.add_task("README 第一版完成")

    panel = NotePanel(service)
    panel.show()
    panel.raise_()
    panel.activateWindow()

    # Process events so the widget renders
    app.processEvents()

    pixmap = panel.grab()
    output_path = PROJECT_ROOT / "docs" / "assets" / "note_panel.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    pixmap.save(str(output_path))
    print(f"Saved screenshot to {output_path}")

    panel.close()
    app.quit()


if __name__ == "__main__":
    main()
