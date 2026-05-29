from pathlib import Path
from typing import Optional


def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_unique_filename(directory: Path, base_name: str, extension: str) -> Path:
    ensure_dir(directory)
    counter = 0
    while True:
        if counter == 0:
            filename = f"{base_name}.{extension}"
        else:
            filename = f"{base_name}_{counter}.{extension}"
        full_path = directory / filename
        if not full_path.exists():
            return full_path
        counter += 1


def validate_input_file(path: Optional[str]) -> bool:
    if not path:
        return False
    p = Path(path)
    return p.exists() and p.suffix.lower() in (".xlsx", ".xls")


def validate_output_dir(path: Optional[str]) -> bool:
    if not path:
        return False
    p = Path(path)
    return p.exists() and p.is_dir()
