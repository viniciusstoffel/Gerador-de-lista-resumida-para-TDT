from pathlib import Path
from app.models.output_row import AnalogOutputRow, DiscreteOutputRow, AdOutputRow
from app.core.error_handler import ErrorHandler
from app.services.excel_writer import ExcelWriter
from app.utils.constants import OUTPUT_ANALOG_COLS, OUTPUT_DISCRETE_COLS, OUTPUT_AD_COLS, ERROR_SHEET_COLS
from app.core import logger as log


class Exporter:
    def __init__(self, output_path: Path):
        self._output_path = output_path
        self._writer = ExcelWriter()

    def export(
        self,
        analog_rows: list[AnalogOutputRow],
        discrete_rows: list[DiscreteOutputRow],
        error_handler: ErrorHandler,
        ad_rows: list[AdOutputRow] | None = None,
    ):
        log.info(f"Exportando {len(analog_rows)} sinais analógicos...")
        if analog_rows:
            analog_data = [
                [r.sigla, r.modulo, r.nome, r.escala or "", r.index_dnp3 or "", r.aor]
                for r in analog_rows
            ]
            self._writer.create_sheet("Analogicos", OUTPUT_ANALOG_COLS, analog_data)

        log.info(f"Exportando {len(discrete_rows)} sinais discretos...")
        if discrete_rows:
            discrete_data = [
                [r.sigla, r.modulo, r.nome, r.index_dnp3_entrada or "", r.index_dnp3_comando or "", r.aor]
                for r in discrete_rows
            ]
            self._writer.create_sheet("Discreto", OUTPUT_DISCRETE_COLS, discrete_data)

        if ad_rows:
            log.info(f"Exportando {len(ad_rows)} sinais analógicos discretos...")
            ad_data = [
                [
                    r.sigla,
                    r.modulo,
                    r.nome,
                    r.escala or "",
                    r.index_dnp3 or "",
                    r.index_dnp3_entrada or "",
                    r.index_dnp3_comando or "",
                    r.aor,
                ]
                for r in ad_rows
            ]
            self._writer.create_sheet("Analogico Discreto", OUTPUT_AD_COLS, ad_data)

        if error_handler.has_errors:
            log.info(f"Exportando {error_handler.count} erros...")
            error_data = [e.to_list() for e in error_handler.errors]
            self._writer.create_sheet("Erros", ERROR_SHEET_COLS, error_data)

        self._writer.save(self._output_path)
        self._writer.close()
        log.info(f"Arquivo salvo: {self._output_path}")

    @property
    def output_path(self) -> Path:
        return self._output_path
