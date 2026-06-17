import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import unittest
import tempfile
from pathlib import Path
from openpyxl import load_workbook
from app.core.exporter import Exporter
from app.core.error_handler import ErrorHandler
from app.models.output_row import AnalogOutputRow, DiscreteOutputRow, AdOutputRow


class TestExporter(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.output_path = Path(self.temp_dir) / "test_output.xlsx"

    def test_export_analog(self):
        error_handler = ErrorHandler()
        exporter = Exporter(self.output_path)
        analog_rows = [
            AnalogOutputRow(sigla="IA", nome="CORRENTE FASE A", escala="1", index_dnp3="100"),
            AnalogOutputRow(sigla="IB", nome="CORRENTE FASE B", escala="1", index_dnp3="101"),
        ]
        exporter.export(analog_rows, [], error_handler)
        self.assertTrue(self.output_path.exists())
        wb = load_workbook(self.output_path)
        self.assertIn("Analogicos", wb.sheetnames)
        ws = wb["Analogicos"]
        self.assertEqual(ws.cell(row=2, column=1).value, "IA")
        wb.close()

    def test_export_discrete(self):
        error_handler = ErrorHandler()
        exporter = Exporter(self.output_path)
        discrete_rows = [
            DiscreteOutputRow(sigla="XCBR", nome="DISJUNTOR", index_dnp3_entrada="200", index_dnp3_comando="201"),
        ]
        exporter.export([], discrete_rows, error_handler)
        self.assertTrue(self.output_path.exists())
        wb = load_workbook(self.output_path)
        self.assertIn("Discreto", wb.sheetnames)
        ws = wb["Discreto"]
        self.assertEqual(ws.cell(row=2, column=1).value, "XCBR")
        wb.close()

    def test_export_ad(self):
        error_handler = ErrorHandler()
        exporter = Exporter(self.output_path)
        ad_rows = [
            AdOutputRow(
                sigla="TR1", nome="TAP TR", escala="1",
                index_dnp3="100", index_dnp3_entrada="100",
                index_dnp3_comando="101",
            ),
        ]
        exporter.export([], [], error_handler, ad_rows=ad_rows)
        self.assertTrue(self.output_path.exists())
        wb = load_workbook(self.output_path)
        self.assertIn("Analogico Discreto", wb.sheetnames)
        ws = wb["Analogico Discreto"]
        self.assertEqual(ws.cell(row=2, column=1).value, "TR1")
        self.assertEqual(ws.cell(row=1, column=2).value, "MÓDULO")
        self.assertEqual(ws.cell(row=1, column=5).value, "INDEX DNP3")
        self.assertEqual(ws.cell(row=1, column=8).value, "AOR")
        wb.close()

    def test_export_with_errors(self):
        error_handler = ErrorHandler()
        error_handler.add_error("Sheet1", 5, "INVALIDA", "MOD", "A", "Não encontrada")
        exporter = Exporter(self.output_path)
        exporter.export([], [], error_handler)
        self.assertTrue(self.output_path.exists())
        wb = load_workbook(self.output_path)
        self.assertIn("Erros", wb.sheetnames)
        ws = wb["Erros"]
        self.assertEqual(ws.cell(row=2, column=3).value, "INVALIDA")
        wb.close()


if __name__ == "__main__":
    unittest.main()
