import unicodedata
import re


def normalize_text(text: object) -> str:
    if text is None:
        return ""
    raw = str(text).strip()
    raw = raw.upper()
    raw = re.sub(r"\s+", " ", raw)
    raw = raw.replace(" ", "")
    return raw


def remove_accents(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def normalize_sigla(text: object) -> str:
    return normalize_text(text)


def safe_str(value: object, default: str = "") -> str:
    if value is None:
        return default
    return str(value).strip()
