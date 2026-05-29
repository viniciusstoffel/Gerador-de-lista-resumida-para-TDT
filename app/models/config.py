from dataclasses import dataclass, field
from typing import Optional


@dataclass
class AppConfig:
    last_input_dir: Optional[str] = None
    last_output_dir: Optional[str] = None
    last_adms_path: Optional[str] = None
    theme: str = "superhero"
    recent_files: list = field(default_factory=list)
