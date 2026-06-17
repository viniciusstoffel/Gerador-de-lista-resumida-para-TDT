from pathlib import Path
from typing import Optional, Set, Dict, Callable
import time
from app.services.excel_reader import ExcelReader
from app.core.parser import WorkbookParser
from app.core.preprocessor import Preprocessor
from app.core.validator import Validator
from app.core.matcher import Matcher
from app.core.exporter import Exporter
from app.core.error_handler import ErrorHandler
from app.models.signal import Signal
from app.models.output_row import AnalogOutputRow, DiscreteOutputRow, AdOutputRow
from app.rules.signal_rules import SignalRules
from app.utils.text_utils import safe_str
from app.core import logger as log


StatusCallback = Callable[[str, int, int], None]


def _load_adms_base(adms_path: Path) -> tuple[Set[str], Dict[str, str], Dict[str, str]]:
    log.info(f"Carregando base ADMS: {adms_path.name}")
    reader = ExcelReader(str(adms_path))
    siglas: Set[str] = set()
    names: Dict[str, str] = {}
    de_para: Dict[str, str] = {}

    for sheet_name in reader.sheet_names:
        ws = reader.get_sheet(sheet_name)
        if ws is None:
            continue
        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, values_only=False):
            sigla_cell = row[0].value if len(row) > 0 else None
            name_cell = row[1].value if len(row) > 1 else None
            if sigla_cell and str(sigla_cell).strip():
                raw = safe_str(sigla_cell).upper().strip()
                siglas.add(raw)
                if name_cell:
                    names[raw] = safe_str(name_cell)
        if sheet_name.upper() == "DE->PARA":
            for row in ws.iter_rows(min_row=2, max_row=ws.max_row, values_only=True):
                if row[0] and row[1]:
                    old = safe_str(row[0]).upper().strip()
                    new = safe_str(row[1]).upper().strip()
                    if old and new:
                        de_para[old] = new

    reader.close()
    log.info(f"Base ADMS carregada: {len(siglas)} siglas, {len(de_para)} mapeamentos DE->PARA")
    return siglas, names, de_para


class Pipeline:
    def __init__(self, status_callback: Optional[StatusCallback] = None):
        self._status_callback = status_callback or (lambda msg, cur, tot: None)
        self._error_handler = ErrorHandler()

    def _update_status(self, message: str, current: int = 0, total: int = 0):
        self._status_callback(message, current, total)

    def run(
        self,
        input_path: Path,
        output_path: Path,
        adms_path: Path,
    ) -> tuple[bool, int, int, Path]:
        start_time = time.time()
        log.start_log_session()
        self._error_handler.clear()

        log.info("=" * 60)
        log.info("INICIANDO PROCESSAMENTO TDT")
        log.info(f"Input:  {input_path}")
        log.info(f"Output: {output_path}")
        log.info(f"ADMS:   {adms_path}")
        log.info("=" * 60)

        self._update_status("Carregando base ADMS...", 0, 100)
        try:
            adms_siglas, adms_names, de_para_map = _load_adms_base(adms_path)
        except Exception as e:
            log.exception(f"Erro ao carregar base ADMS: {e}")
            return False, 0, 1, output_path

        self._update_status("Lendo arquivo de input...", 5, 100)
        try:
            input_reader = ExcelReader(str(input_path))
            sheets = [(input_reader.get_sheet(n), n) for n in input_reader.sheet_names]
            sheets = [(ws, name) for ws, name in sheets if ws is not None]
            log.info(f"Planilhas encontradas: {len(sheets)}")
            for _, name in sheets:
                log.info(f"  - {name}")
        except Exception as e:
            log.exception(f"Erro ao ler input: {e}")
            return False, 0, 1, output_path

        self._update_status("Parseando sinais...", 10, 100)
        try:
            parser = WorkbookParser(sheets)
            all_signals = parser.parse_all()
            log.info(f"Total de sinais encontrados (bruto): {len(all_signals)}")
        except Exception as e:
            log.exception(f"Erro ao parsear: {e}")
            return False, 0, 1, output_path

        self._update_status("Aplicando regras de inclusão...", 20, 100)
        filtered_signals = [s for s in all_signals if SignalRules.should_include(s.utilizado)]
        log.info(f"Sinais com Utilizado=SIM: {len(filtered_signals)}")

        self._update_status("Normalizando sinais...", 25, 100)
        for s in filtered_signals:
            s.sigla = Preprocessor.normalize_sigla(s.sigla)
            s.modulo = Preprocessor.normalize_signal_text(s.modulo)

        self._update_status("Validando contra base ADMS...", 30, 100)
        validator = Validator(adms_siglas, adms_names)
        valid_signals: list[Signal] = []
        total = len(filtered_signals)

        for idx, signal in enumerate(filtered_signals):
            result = validator.validate(signal)
            if result.found_in_adms:
                valid_signals.append(signal)
                self._update_status(f"✓ {signal.sigla} encontrado", idx + 1, total)
                log.info(f"OK   [{signal.modulo}] {signal.sigla} ({signal.tipo})")
            elif signal.is_ad:
                valid_signals.append(signal)
                self._update_status(f"✓ {signal.sigla} (A/D, sem ADMS)", idx + 1, total)
                log.info(f"A/D  [{signal.modulo}] {signal.sigla} - incluído sem match ADMS")
            else:
                self._error_handler.add_signal_error(signal, result.error_message or "Não encontrado na base ADMS")
                self._update_status(f"✗ {signal.sigla} não encontrado", idx + 1, total)
                log.warning(f"MISS [{signal.modulo}] {signal.sigla} ({signal.tipo}) - não encontrado")

        log.info(f"Sinais válidos: {len(valid_signals)}")
        log.info(f"Erros: {self._error_handler.count}")

        self._update_status("Associando pares Discreto+Comando...", 70, 100)
        matcher = Matcher(adms_siglas, adms_names, de_para_map)
        pairs = matcher.detect_pair(valid_signals)
        log.info(f"Pares detectados: {len(pairs)}")

        self._update_status("Montando linhas de output...", 80, 100)
        analog_rows: list[AnalogOutputRow] = []
        discrete_rows: list[DiscreteOutputRow] = []
        ad_rows: list[AdOutputRow] = []

        for disc, cmd in pairs:
            if disc and disc.is_analog:
                analog_rows.append(AnalogOutputRow(
                    sigla=disc.sigla,
                    modulo=disc.modulo,
                    nome=disc.nome,
                    escala=disc.escala,
                    index_dnp3=disc.index_dnp3,
                ))
            elif disc and disc.is_discrete:
                row = DiscreteOutputRow(
                    sigla=disc.sigla,
                    modulo=disc.modulo,
                    nome=disc.nome,
                    index_dnp3_comando=disc.index_dnp3,
                    index_dnp3_entrada=disc.index_dnp3,
                )
                if cmd:
                    if cmd.index_dnp3:
                        row.index_dnp3_comando = cmd.index_dnp3
                    if cmd.control_code:
                        pass
                discrete_rows.append(row)
            elif disc and disc.is_ad:
                row = AdOutputRow(
                    sigla=disc.sigla,
                    modulo=disc.modulo,
                    nome=disc.nome,
                    escala=disc.escala,
                    index_dnp3=disc.index_dnp3,
                    index_dnp3_entrada=disc.index_dnp3,
                    index_dnp3_comando=disc.index_dnp3,
                )
                if cmd and cmd.index_dnp3:
                    row.index_dnp3_comando = cmd.index_dnp3
                ad_rows.append(row)
            elif cmd and cmd.is_command:
                discrete_rows.append(DiscreteOutputRow(
                    sigla=cmd.sigla,
                    modulo=cmd.modulo,
                    nome=cmd.nome,
                    index_dnp3_comando=cmd.index_dnp3,
                ))

        log.info(f"Linhas analógicas: {len(analog_rows)}")
        log.info(f"Linhas discretas: {len(discrete_rows)}")
        log.info(f"Linhas A/D: {len(ad_rows)}")

        self._update_status("Exportando...", 90, 100)
        try:
            exporter = Exporter(output_path)
            exporter.export(analog_rows, discrete_rows, self._error_handler, ad_rows=ad_rows)
        except Exception as e:
            log.exception(f"Erro ao exportar: {e}")
            return False, len(valid_signals), self._error_handler.count, output_path

        elapsed = time.time() - start_time
        minutes = int(elapsed // 60)
        seconds = int(elapsed % 60)

        log.info("=" * 60)
        log.info("PROCESSAMENTO CONCLUÍDO")
        log.info(f"Sinais válidos: {len(valid_signals)}")
        log.info(f"Sinais com erro: {self._error_handler.count}")
        log.info(f"Tempo: {minutes}m {seconds}s")
        log.info(f"Output: {output_path}")
        log.info("=" * 60)

        self._update_status("Concluído!", 100, 100)
        input_reader.close()

        return True, len(valid_signals), self._error_handler.count, output_path
