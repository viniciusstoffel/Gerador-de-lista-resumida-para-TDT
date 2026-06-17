from pathlib import Path

APP_NAME = "TDT Generator"
APP_VERSION = "1.0.0"
COMPANY_NAME = "TDT/ADMS"

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_DIR = PROJECT_ROOT / "app"
DATA_DIR = PROJECT_ROOT / "data"
INPUT_DIR = DATA_DIR / "inputs"
OUTPUT_DIR = DATA_DIR / "outputs"
LOGS_DIR = DATA_DIR / "logs"
TEMP_DIR = DATA_DIR / "temp"
REFERENCES_DIR = DATA_DIR / "references"
CONFIG_DIR = APP_DIR / "config"

SETTINGS_FILE = CONFIG_DIR / "settings.json"
MAPPINGS_FILE = CONFIG_DIR / "mappings.json"

SIGNAL_TYPES = {"A": "Analógico", "C": "Comando", "D": "Discreto", "A/D": "Analógico Discreto"}

INPUT_HEADER_KEYWORDS = [
    "UTILIZADO?",
    "SUBESTAÇÃO",
    "MÓDULO",
    "EQUIPAMENTO",
    "TIPO",
    "DESCRIÇÃO DO PONTO",
    "SIGLA SINAL",
    "NOME",
    "Tipo",
    "Nível Lógico 0",
    "Nível Lógico 1",
    "Escala",
    "Control Code / Qualificador",
    "INDEX DNP3",
]

INPUT_HEADER_SIGLA_COL = 7
INPUT_HEADER_TIPO_COL = 5
INPUT_HEADER_MODULO_COL = 3
INPUT_HEADER_EQUIP_COL = 4
INPUT_HEADER_DESCRICAO_COL = 6
INPUT_HEADER_NOME_COL = 8
INPUT_HEADER_UTILIZADO_COL = 1
INPUT_HEADER_SUB_COL = 2
INPUT_HEADER_TIPO_PONTO_COL = 9
INPUT_HEADER_NIVEL0_COL = 10
INPUT_HEADER_NIVEL1_COL = 11
INPUT_HEADER_ESCALA_COL = 12
INPUT_HEADER_CTRL_COL = 13
INPUT_HEADER_DNP3_COL = 14

OUTPUT_ANALOG_COLS = ["SIGLA SINAL", "MÓDULO", "NOME", "Escala", "INDEX DNP3", "AOR"]
OUTPUT_DISCRETE_COLS = [
    "SIGLA SINAL",
    "MÓDULO",
    "NOME",
    "INDEX DNP3 - Entrada",
    "INDEX DNP3 - Comando",
    "AOR",
]

OUTPUT_AD_COLS = [
    "SIGLA SINAL",
    "MÓDULO",
    "NOME",
    "Escala",
    "INDEX DNP3",
    "INDEX DNP3 - Entrada",
    "INDEX DNP3 - Comando",
    "AOR",
]

ERROR_SHEET_COLS = [
    "Aba",
    "Linha",
    "SIGLA SINAL",
    "Módulo",
    "Tipo",
    "Motivo",
]

LOG_DATETIME_FORMAT = "%Y-%m-%d_%H-%M-%S"
LOG_FORMAT = "%(asctime)s [%(levelname)s] %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
