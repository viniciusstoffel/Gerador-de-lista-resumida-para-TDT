from openpyxl import load_workbook
from openpyxl.worksheet.worksheet import Worksheet
from pathlib import Path
from typing import Optional


class ExcelReader:
    def __init__(self, file_path: str, data_only: bool = True):
        self.file_path = Path(file_path)
        self._wb = load_workbook(str(self.file_path), data_only=data_only)

    @property
    def sheet_names(self) -> list[str]:
        return self._wb.sheetnames

    def get_sheet(self, name: str) -> Optional[Worksheet]:
        if name in self._wb.sheetnames:
            return self._wb[name]
        return None

    def get_all_sheets(self) -> list[Worksheet]:
        return [self._wb[name] for name in self._wb.sheetnames]

    def close(self):
        if self._wb:
            self._wb.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
