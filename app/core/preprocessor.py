from app.utils.text_utils import normalize_sigla, normalize_text


class Preprocessor:
    @staticmethod
    def normalize_signal_text(text: object) -> str:
        return normalize_text(text)

    @staticmethod
    def normalize_sigla(sigla: object) -> str:
        return normalize_sigla(sigla)

    @staticmethod
    def prepare_for_matching(sigla: str) -> str:
        return sigla.strip().upper()
