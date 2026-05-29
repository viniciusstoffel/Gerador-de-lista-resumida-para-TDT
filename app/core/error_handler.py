from dataclasses import dataclass
from app.models.signal import Signal


@dataclass
class ProcessError:
    sheet_name: str
    row: int
    sigla: str
    modulo: str
    tipo: str
    reason: str

    def to_list(self) -> list:
        return [self.sheet_name, self.row, self.sigla, self.modulo, self.tipo, self.reason]


class ErrorHandler:
    def __init__(self):
        self._errors: list[ProcessError] = []

    def add_error(self, sheet_name: str, row: int, sigla: str, modulo: str, tipo: str, reason: str):
        self._errors.append(ProcessError(
            sheet_name=sheet_name,
            row=row,
            sigla=sigla,
            modulo=modulo,
            tipo=tipo,
            reason=reason,
        ))

    def add_signal_error(self, signal: Signal, reason: str):
        self.add_error(
            sheet_name=signal.sheet_name,
            row=signal.row,
            sigla=signal.sigla,
            modulo=signal.modulo,
            tipo=signal.tipo,
            reason=reason,
        )

    @property
    def errors(self) -> list[ProcessError]:
        return list(self._errors)

    @property
    def count(self) -> int:
        return len(self._errors)

    @property
    def has_errors(self) -> bool:
        return len(self._errors) > 0

    def clear(self):
        self._errors.clear()
