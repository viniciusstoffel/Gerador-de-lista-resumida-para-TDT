from dataclasses import dataclass
from typing import Optional


@dataclass
class Signal:
    sheet_name: str
    row: int
    utilizado: str
    subestacao: str
    modulo: str
    equipamento: str
    tipo: str
    descricao: str
    sigla: str
    nome: str
    tipo_ponto: Optional[str] = None
    nivel_logico_0: Optional[str] = None
    nivel_logico_1: Optional[str] = None
    escala: Optional[str] = None
    control_code: Optional[str] = None
    index_dnp3: Optional[str] = None

    @property
    def composite_key(self) -> str:
        return f"{self.modulo}_{self.sigla}".upper()

    @property
    def is_analog(self) -> bool:
        return self.tipo.upper() == "A"

    @property
    def is_command(self) -> bool:
        return self.tipo.upper() == "C"

    @property
    def is_discrete(self) -> bool:
        return self.tipo.upper() == "D"

    @property
    def is_ad(self) -> bool:
        return self.tipo.upper() == "A/D"
