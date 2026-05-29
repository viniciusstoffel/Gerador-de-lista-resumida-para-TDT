import json
from pathlib import Path
from app.models.config import AppConfig
from app.utils.constants import SETTINGS_FILE


class ConfigService:
    def __init__(self):
        self._config = AppConfig()
        self._load()

    def _load(self):
        if SETTINGS_FILE.exists():
            try:
                with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self._config.last_input_dir = data.get("last_input_dir")
                self._config.last_output_dir = data.get("last_output_dir")
                self._config.last_adms_path = data.get("last_adms_path")
                self._config.theme = data.get("theme", "superhero")
                self._config.recent_files = data.get("recent_files", [])
            except (json.JSONDecodeError, KeyError):
                pass

    def save(self):
        SETTINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "last_input_dir": self._config.last_input_dir,
            "last_output_dir": self._config.last_output_dir,
            "last_adms_path": self._config.last_adms_path,
            "theme": self._config.theme,
            "recent_files": self._config.recent_files[-5:],
        }
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    @property
    def config(self) -> AppConfig:
        return self._config

    def set_last_input_dir(self, path: str):
        self._config.last_input_dir = path
        self.save()

    def set_last_output_dir(self, path: str):
        self._config.last_output_dir = path
        self.save()

    def set_last_adms_path(self, path: str):
        self._config.last_adms_path = path
        self.save()

    def add_recent_file(self, path: str):
        if path in self._config.recent_files:
            self._config.recent_files.remove(path)
        self._config.recent_files.insert(0, path)
        self._config.recent_files = self._config.recent_files[:5]
        self.save()
