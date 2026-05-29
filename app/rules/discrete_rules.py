class DiscreteRules:
    @staticmethod
    def validate_logic_level(value: object) -> bool:
        if value is None or value == "-":
            return True
        return bool(str(value).strip())
