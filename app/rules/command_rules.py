class CommandRules:
    @staticmethod
    def validate_control_code(value: object) -> bool:
        if value is None or value == "-":
            return True
        return bool(str(value).strip())
