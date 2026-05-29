from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from pathlib import Path
from typing import Optional


class ExcelWriter:
    HEADER_FONT = Font(name="Calibri", bold=True, size=11, color="FFFFFF")
    HEADER_FILL = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
    HEADER_ALIGNMENT = Alignment(horizontal="center", vertical="center", wrap_text=True)
    CELL_ALIGNMENT = Alignment(horizontal="left", vertical="center")
    THIN_BORDER = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )

    def __init__(self):
        self._wb = Workbook()

    def write_header(self, ws, headers: list[str]):
        for col_idx, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_idx, value=header)
            cell.font = self.HEADER_FONT
            cell.fill = self.HEADER_FILL
            cell.alignment = self.HEADER_ALIGNMENT
            cell.border = self.THIN_BORDER

    def write_rows(self, ws, rows: list[list], start_row: int = 2):
        for row_idx, row_data in enumerate(rows, start_row):
            for col_idx, value in enumerate(row_data, 1):
                cell = ws.cell(row=row_idx, column=col_idx, value=value)
                cell.alignment = self.CELL_ALIGNMENT
                cell.border = self.THIN_BORDER

    def create_sheet(self, name: str, headers: list[str], rows: list[list], index: Optional[int] = None):
        if name in self._wb.sheetnames:
            del self._wb[name]
        if index is not None:
            ws = self._wb.create_sheet(name, index)
        else:
            ws = self._wb.create_sheet(name)
        self.write_header(ws, headers)
        self.write_rows(ws, rows)
        return ws

    def save(self, path: Path):
        if "Sheet" in self._wb.sheetnames:
            del self._wb["Sheet"]
        self._wb.save(str(path))

    def close(self):
        if self._wb:
            self._wb.close()
