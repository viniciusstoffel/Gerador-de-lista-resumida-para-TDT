from openpyxl import load_workbook
from typing import Optional


def open_workbook(path: str, data_only: bool = True):
    return load_workbook(path, data_only=data_only)


def get_sheet_names(wb) -> list[str]:
    return wb.sheetnames


def get_cell_value(cell) -> Optional[object]:
    if cell is None:
        return None
    return cell.value


def safe_cell_value(cell, default: str = "") -> str:
    val = get_cell_value(cell)
    if val is None:
        return default
    return str(val).strip()
