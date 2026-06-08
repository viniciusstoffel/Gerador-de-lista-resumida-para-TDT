



class SignalRules:
    VALID_TYPES = {"A", "C", "D", "A/D"}

    @staticmethod
    def is_valid_type(tipo: str) -> bool:
        return tipo.upper() in SignalRules.VALID_TYPES

    @staticmethod
    def should_include(utilizado: str) -> bool:
        return utilizado.upper() == "SIM"

    @staticmethod
    def infer_type_from_sigla(sigla: str) -> str:
        return ""
