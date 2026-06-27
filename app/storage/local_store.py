import json
import os
from copy import deepcopy
from datetime import date
from pathlib import Path
from typing import Any, Dict, Optional


DEFAULT_DATA = {
    "version": 1,
    "settings": {
        "last_selected_date": date.today().isoformat(),
        "floating_position": None,
        "theme": "cute_simple",
    },
    "days": {},
}


class LocalStore:
    """Read and write the app JSON data file."""

    def __init__(self, data_path: Optional[Path] = None) -> None:
        self.data_path = data_path or self.default_data_path()
        self.data_path.parent.mkdir(parents=True, exist_ok=True)
        self.data = self.load()

    @staticmethod
    def default_data_path() -> Path:
        appdata = os.getenv("APPDATA")
        if appdata:
            base_dir = Path(appdata)
        else:
            base_dir = Path.home() / "AppData" / "Roaming"
        return base_dir / "StickyNote" / "sticky_note_data.json"

    def load(self) -> Dict[str, Any]:
        if not self.data_path.exists() or self.data_path.stat().st_size == 0:
            data = self.default_data()
            self.save(data)
            return data

        try:
            with self.data_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except (OSError, json.JSONDecodeError):
            data = self.default_data()
            self.save(data)
            return data

        return self.normalize(data)

    def save(self, data: Optional[Dict[str, Any]] = None) -> None:
        if data is not None:
            self.data = self.normalize(data)
        self.data_path.parent.mkdir(parents=True, exist_ok=True)
        with self.data_path.open("w", encoding="utf-8") as file:
            json.dump(self.data, file, ensure_ascii=False, indent=2)

    def default_data(self) -> Dict[str, Any]:
        data = deepcopy(DEFAULT_DATA)
        data["settings"]["last_selected_date"] = date.today().isoformat()
        return data

    def normalize(self, data: Dict[str, Any]) -> Dict[str, Any]:
        normalized = self.default_data()
        if isinstance(data, dict):
            normalized["version"] = data.get("version", 1)
            settings = data.get("settings", {})
            if isinstance(settings, dict):
                normalized["settings"].update(settings)
            days = data.get("days", {})
            if isinstance(days, dict):
                normalized["days"] = days
        return normalized

    def get_data(self) -> Dict[str, Any]:
        return self.data
