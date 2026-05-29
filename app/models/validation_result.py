from dataclasses import dataclass
from typing import Optional
from .signal import Signal


@dataclass
class ValidationResult:
    signal: Signal
    is_valid: bool
    found_in_adms: bool
    adms_sigla: Optional[str] = None
    adms_name: Optional[str] = None
    error_message: Optional[str] = None

    @property
    def status_label(self) -> str:
        if self.is_valid and self.found_in_adms:
            return "VALIDO"
        return "INVALIDO"

    @property
    def display_message(self) -> str:
        sigla = self.signal.sigla
        if self.found_in_adms:
            return f"✓ {sigla} encontrado"
        return f"✗ {sigla} não encontrado"
