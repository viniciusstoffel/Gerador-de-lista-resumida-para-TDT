import logging
from pathlib import Path
from datetime import datetime
from typing import Optional
from app.utils.constants import LOGS_DIR, LOG_DATETIME_FORMAT, LOG_FORMAT, LOG_DATE_FORMAT


class LogService:
    def __init__(self):
        self._logger: Optional[logging.Logger] = None
        self._log_file: Optional[Path] = None
        self._console_handler: Optional[logging.Handler] = None

    def start_new_session(self) -> Path:
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime(LOG_DATETIME_FORMAT)
        self._log_file = LOGS_DIR / f"{timestamp}.log"

        self._logger = logging.getLogger(f"TDT_{timestamp}")
        self._logger.setLevel(logging.DEBUG)
        self._logger.handlers.clear()

        file_handler = logging.FileHandler(self._log_file, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(LOG_FORMAT, datefmt=LOG_DATE_FORMAT)
        file_handler.setFormatter(file_formatter)
        self._logger.addHandler(file_handler)

        self._console_handler = logging.StreamHandler()
        self._console_handler.setLevel(logging.INFO)
        console_formatter = logging.Formatter("%(message)s")
        self._console_handler.setFormatter(console_formatter)
        self._logger.addHandler(self._console_handler)

        return self._log_file

    def get_logger(self) -> logging.Logger:
        if self._logger is None:
            self.start_new_session()
        return self._logger

    def get_log_file(self) -> Optional[Path]:
        return self._log_file

    def info(self, message: str):
        self.get_logger().info(message)

    def debug(self, message: str):
        self.get_logger().debug(message)

    def warning(self, message: str):
        self.get_logger().warning(message)

    def error(self, message: str):
        self.get_logger().error(message)

    def exception(self, message: str):
        self.get_logger().exception(message)
