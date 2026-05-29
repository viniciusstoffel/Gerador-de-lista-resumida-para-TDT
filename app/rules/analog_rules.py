class AnalogRules:
    @staticmethod
    def validate_scale(scale: object) -> bool:
        if scale is None:
            return True
        try:
            float(str(scale).replace(",", "."))
            return True
        except ValueError:
            return False

    @staticmethod
    def format_scale(scale: object) -> object:
        if scale is None:
            return None
        try:
            return float(str(scale).replace(",", "."))
        except ValueError:
            return scale
