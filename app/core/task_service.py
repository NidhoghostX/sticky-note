from copy import deepcopy
from datetime import date, datetime
from typing import Any, Dict, List, Optional, Tuple
from uuid import uuid4

from app.storage.local_store import LocalStore


class TaskService:
    def __init__(self, store: LocalStore) -> None:
        self.store = store
        self.selected_date = self.today()
        self.set_selected_date(self.selected_date)

    def add_task(self, title: str) -> Dict[str, Any]:
        title = title.strip()
        if not title:
            raise ValueError("Task title cannot be empty.")

        task_date = self.get_selected_date()
        now = datetime.now().replace(microsecond=0).isoformat()
        task = {
            "id": f"task_{uuid4()}",
            "title": title,
            "description": "",
            "date": task_date,
            "completed": False,
            "children": [],
            "created_at": now,
            "updated_at": now,
        }

        data = self.store.get_data()
        data.setdefault("days", {}).setdefault(task_date, []).append(task)
        data.setdefault("settings", {})["last_selected_date"] = task_date
        self.store.save(data)
        return task

    def complete_task(self, task_id: str, completed: Optional[bool] = None) -> Dict[str, Any]:
        task, _ = self._find_task(task_id)
        if task is None:
            raise ValueError(f"Task not found: {task_id}")

        task["completed"] = (not task.get("completed", False)) if completed is None else bool(completed)
        task["updated_at"] = datetime.now().replace(microsecond=0).isoformat()
        self.store.save()
        return task

    def delete_task(self, task_id: str) -> bool:
        data = self.store.get_data()
        for tasks in data.get("days", {}).values():
            if self._delete_from_list(tasks, task_id):
                self.store.save(data)
                return True
        return False

    def list_today_tasks(self) -> List[Dict[str, Any]]:
        return self.list_tasks(self.today())

    def list_tasks(self, task_date: Optional[str] = None) -> List[Dict[str, Any]]:
        selected_date = task_date or self.get_selected_date()
        self._validate_date(selected_date)
        data = self.store.get_data()
        days = data.setdefault("days", {})
        tasks = [deepcopy(task) for task in days.get(selected_date, [])]
        tasks.extend(self._carried_unfinished_tasks(selected_date, days))
        return tasks

    def get_selected_date(self) -> str:
        return self.selected_date

    def set_selected_date(self, selected_date: str) -> None:
        self._validate_date(selected_date)
        self.selected_date = selected_date
        data = self.store.get_data()
        data.setdefault("settings", {})["last_selected_date"] = selected_date
        self.store.save(data)

    @staticmethod
    def today() -> str:
        return date.today().isoformat()

    @staticmethod
    def _validate_date(date_value: str) -> None:
        date.fromisoformat(date_value)

    def _find_task(self, task_id: str) -> Tuple[Optional[Dict[str, Any]], Optional[List[Dict[str, Any]]]]:
        for tasks in self.store.get_data().get("days", {}).values():
            found = self._find_in_list(tasks, task_id)
            if found[0] is not None:
                return found
        return None, None

    def _carried_unfinished_tasks(
        self,
        selected_date: str,
        days: Dict[str, List[Dict[str, Any]]],
    ) -> List[Dict[str, Any]]:
        carried_tasks = []
        selected_day = date.fromisoformat(selected_date)
        for task_date in sorted(days):
            try:
                source_day = date.fromisoformat(task_date)
            except ValueError:
                continue
            if source_day >= selected_day:
                continue
            for task in days.get(task_date, []):
                if task.get("completed"):
                    continue
                carried_task = deepcopy(task)
                carried_task["_is_carried"] = True
                carried_task["_carried_from_date"] = task.get("date", task_date)
                carried_tasks.append(carried_task)
        return carried_tasks

    def _find_in_list(
        self,
        tasks: List[Dict[str, Any]],
        task_id: str,
    ) -> Tuple[Optional[Dict[str, Any]], Optional[List[Dict[str, Any]]]]:
        for task in tasks:
            if task.get("id") == task_id:
                return task, tasks
            found = self._find_in_list(task.get("children", []), task_id)
            if found[0] is not None:
                return found
        return None, None

    def _delete_from_list(self, tasks: List[Dict[str, Any]], task_id: str) -> bool:
        for index, task in enumerate(tasks):
            if task.get("id") == task_id:
                del tasks[index]
                return True
            if self._delete_from_list(task.get("children", []), task_id):
                return True
        return False
