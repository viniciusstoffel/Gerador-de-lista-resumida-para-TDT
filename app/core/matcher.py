from app.models.signal import Signal
from typing import Set, Dict, Optional, Tuple


class Matcher:
    def __init__(self, adms_siglas: Set[str], adms_names: Dict[str, str], de_para_map: Dict[str, str]):
        self._adms_siglas = adms_siglas
        self._adms_names = adms_names
        self._de_para_map = de_para_map

    def find_match(self, sigla: str) -> Optional[str]:
        normalized = sigla.strip().upper()
        if normalized in self._adms_siglas:
            return normalized
        if normalized in self._de_para_map:
            mapped = self._de_para_map[normalized]
            if mapped in self._adms_siglas:
                return mapped
        return None

    def get_adms_name(self, sigla: str) -> str:
        normalized = sigla.strip().upper()
        return self._adms_names.get(normalized, "")

    def detect_pair(self, signals: list[Signal]) -> list[Tuple[Optional[Signal], Optional[Signal]]]:
        analogs = [s for s in signals if s.is_analog]
        discrete_signals = [s for s in signals if s.is_discrete]
        ad_signals = [s for s in signals if s.is_ad]
        command_signals = {s.composite_key: s for s in signals if s.is_command}
        pairs: list[Tuple[Optional[Signal], Optional[Signal]]] = []
        for s in analogs:
            pairs.append((s, None))
        used_commands = set()
        for ds in discrete_signals:
            cmd = command_signals.get(ds.composite_key)
            if cmd:
                pairs.append((ds, cmd))
                used_commands.add(ds.composite_key)
            else:
                pairs.append((ds, None))
        for ads in ad_signals:
            cmd = command_signals.get(ads.composite_key)
            if cmd:
                pairs.append((ads, cmd))
                used_commands.add(ads.composite_key)
            else:
                pairs.append((ads, None))
        for s in signals:
            if s.is_command and s.composite_key not in used_commands:
                pairs.append((None, s))
        return pairs
