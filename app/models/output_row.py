from dataclasses import dataclass
from typing import Optional


@dataclass
class AnalogOutputRow:
    sigla: str
    nome: str
    modulo: str = ""
    escala: Optional[str] = None
    index_dnp3: Optional[str] = None
    aor: str = "Trans"


@dataclass
class DiscreteOutputRow:
    sigla: str
    nome: str
    modulo: str = ""
    index_dnp3_entrada: Optional[str] = None
    index_dnp3_comando: Optional[str] = None
    aor: str = "Trans"


@dataclass
class AdOutputRow:
    sigla: str
    nome: str
    modulo: str = ""
    escala: Optional[str] = None
    index_dnp3: Optional[str] = None
    index_dnp3_entrada: Optional[str] = None
    index_dnp3_comando: Optional[str] = None
    aor: str = "Trans"
