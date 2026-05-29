from openpyxl.worksheet.worksheet import Worksheet
from app.models.signal import Signal
from app.utils.constants import INPUT_HEADER_KEYWORDS
from app.utils.text_utils import safe_str


class HeaderDetector:
    HEADER_SET = {kw.upper().strip() for kw in INPUT_HEADER_KEYWORDS}
    MIN_HEADER_MATCH = 5

    @classmethod
    def is_header_row(cls, ws: Worksheet, row: int) -> bool:
        matches = 0
        for cell in ws[row]:
            if cell.value and str(cell.value).upper().strip() in cls.HEADER_SET:
                matches += 1
        return matches >= cls.MIN_HEADER_MATCH

    @classmethod
    def find_header_rows(cls, ws: Worksheet) -> list[int]:
        header_rows = []
        for row in range(1, ws.max_row + 1):
            if cls.is_header_row(ws, row):
                header_rows.append(row)
        return header_rows


class SignalParser:
    def __init__(self, ws: Worksheet, sheet_name: str, header_row: int):
        self._ws = ws
        self._sheet_name = sheet_name
        self._header_row = header_row

    def parse_all(self) -> list[Signal]:
        signals = []
        for row in range(self._header_row + 1, self._ws.max_row + 1):
            sigla = safe_str(self._ws.cell(row=row, column=7).value)
            if not sigla or sigla == "-":
                continue
            signal = Signal(
                sheet_name=self._sheet_name,
                row=row,
                utilizado=safe_str(self._ws.cell(row=row, column=1).value),
                subestacao=safe_str(self._ws.cell(row=row, column=2).value),
                modulo=safe_str(self._ws.cell(row=row, column=3).value),
                equipamento=safe_str(self._ws.cell(row=row, column=4).value),
                tipo=safe_str(self._ws.cell(row=row, column=5).value),
                descricao=safe_str(self._ws.cell(row=row, column=6).value),
                sigla=sigla,
                nome=safe_str(self._ws.cell(row=row, column=8).value),
                tipo_ponto=safe_str(self._ws.cell(row=row, column=9).value) if self._ws.cell(row=row, column=9).value else None,
                nivel_logico_0=safe_str(self._ws.cell(row=row, column=10).value) if self._ws.cell(row=row, column=10).value and self._ws.cell(row=row, column=10).value != "-" else None,
                nivel_logico_1=safe_str(self._ws.cell(row=row, column=11).value) if self._ws.cell(row=row, column=11).value and self._ws.cell(row=row, column=11).value != "-" else None,
                escala=safe_str(self._ws.cell(row=row, column=12).value) if self._ws.cell(row=row, column=12).value and self._ws.cell(row=row, column=12).value != "-" else None,
                control_code=safe_str(self._ws.cell(row=row, column=13).value) if self._ws.cell(row=row, column=13).value and self._ws.cell(row=row, column=13).value != "-" else None,
                index_dnp3=safe_str(self._ws.cell(row=row, column=14).value) if self._ws.cell(row=row, column=14).value and self._ws.cell(row=row, column=14).value != "-" else None,
            )
            signals.append(signal)
        return signals


class SheetParser:
    def __init__(self, ws: Worksheet, sheet_name: str):
        self._ws = ws
        self._sheet_name = sheet_name

    def parse(self) -> list[Signal]:
        all_signals = []
        header_rows = HeaderDetector.find_header_rows(self._ws)
        if not header_rows:
            return all_signals
        for hr in header_rows:
            parser = SignalParser(self._ws, self._sheet_name, hr)
            block_signals = parser.parse_all()
            next_header = min((h for h in header_rows if h > hr), default=self._ws.max_row + 1)
            block_signals = [s for s in block_signals if s.row < next_header]
            all_signals.extend(block_signals)
        return all_signals


class WorkbookParser:
    def __init__(self, sheets: list[tuple[Worksheet, str]]):
        self._sheets = sheets

    def parse_all(self) -> list[Signal]:
        all_signals = []
        for ws, name in self._sheets:
            parser = SheetParser(ws, name)
            signals = parser.parse()
            all_signals.extend(signals)
        return all_signals
