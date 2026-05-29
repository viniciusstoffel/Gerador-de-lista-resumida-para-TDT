from app.models.signal import Signal
from app.models.validation_result import ValidationResult
from app.core.preprocessor import Preprocessor
from app.rules.signal_rules import SignalRules
from typing import Set, Dict


class Validator:
    def __init__(self, adms_siglas: Set[str], adms_names: Dict[str, str]):
        self._adms_siglas = adms_siglas
        self._adms_names = adms_names

    def validate(self, signal: Signal) -> ValidationResult:
        normalized_sigla = Preprocessor.normalize_sigla(signal.sigla)
        if not normalized_sigla:
            return ValidationResult(
                signal=signal,
                is_valid=False,
                found_in_adms=False,
                error_message="Sigla vazia",
            )
        if not signal.tipo or signal.tipo not in SignalRules.VALID_TYPES:
            return ValidationResult(
                signal=signal,
                is_valid=False,
                found_in_adms=False,
                error_message=f"Tipo inválido: {signal.tipo}",
            )
        found = normalized_sigla in self._adms_siglas
        adms_name = self._adms_names.get(normalized_sigla, "")
        return ValidationResult(
            signal=signal,
            is_valid=found,
            found_in_adms=found,
            adms_sigla=normalized_sigla,
            adms_name=adms_name,
            error_message=None if found else f"Sigla {normalized_sigla} não encontrada na base ADMS",
        )
