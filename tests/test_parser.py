import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import unittest
from openpyxl import Workbook
from app.core.parser import HeaderDetector, SignalParser


class TestHeaderDetector(unittest.TestCase):
    def setUp(self):
        self.wb = Workbook()
        self.ws = self.wb.active

    def test_is_header_row_returns_true_for_valid_header(self):
        headers = ["Utilizado?", "SUBESTAÇÃO", "MÓDULO", "EQUIPAMENTO", "TIPO",
                    "DESCRIÇÃO DO PONTO", "SIGLA SINAL", "NOME", "Tipo",
                    "Nível Lógico 0", "Nível Lógico 1", "Escala",
                    "Control Code / Qualificador", "INDEX DNP3"]
        for col, val in enumerate(headers, 1):
            self.ws.cell(row=1, column=col, value=val)
        self.assertTrue(HeaderDetector.is_header_row(self.ws, 1))

    def test_is_header_row_returns_false_for_data_row(self):
        self.ws.cell(row=1, column=1, value="SIM")
        self.ws.cell(row=1, column=2, value="IMA")
        self.assertFalse(HeaderDetector.is_header_row(self.ws, 1))


class TestSignalParser(unittest.TestCase):
    def setUp(self):
        self.wb = Workbook()
        self.ws = self.wb.active
        headers = ["Utilizado?", "SUBESTAÇÃO", "MÓDULO", "EQUIPAMENTO", "TIPO",
                    "DESCRIÇÃO DO PONTO", "SIGLA SINAL", "NOME", "Tipo",
                    "Nível Lógico 0", "Nível Lógico 1", "Escala",
                    "Control Code / Qualificador", "INDEX DNP3"]
        for col, val in enumerate(headers, 1):
            self.ws.cell(row=1, column=col, value=val)
        self.ws.cell(row=2, column=1, value="SIM")
        self.ws.cell(row=2, column=2, value="IMA")
        self.ws.cell(row=2, column=3, value="AL")
        self.ws.cell(row=2, column=4, value="DJ")
        self.ws.cell(row=2, column=5, value="A")
        self.ws.cell(row=2, column=6, value="CORRENTE")
        self.ws.cell(row=2, column=7, value="IA")
        self.ws.cell(row=2, column=8, value="NOME_TESTE")

    def test_parse_signal(self):
        parser = SignalParser(self.ws, "TestSheet", 1)
        signals = parser.parse_all()
        self.assertEqual(len(signals), 1)
        self.assertEqual(signals[0].sigla, "IA")
        self.assertEqual(signals[0].tipo, "A")
        self.assertEqual(signals[0].modulo, "AL")


if __name__ == "__main__":
    unittest.main()
