import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import unittest
from app.models.signal import Signal
from app.core.validator import Validator


class TestValidator(unittest.TestCase):
    def setUp(self):
        self.adms_siglas = {"IA", "IB", "IC", "XCBR"}
        self.adms_names = {"IA": "CORRENTE FASE A"}
        self.validator = Validator(self.adms_siglas, self.adms_names)

    def _make_signal(self, sigla="IA", tipo="A", modulo="AL"):
        return Signal(
            sheet_name="Test",
            row=1,
            utilizado="SIM",
            subestacao="IMA",
            modulo=modulo,
            equipamento="DJ",
            tipo=tipo,
            descricao="Teste",
            sigla=sigla,
            nome="Nome Teste",
        )

    def test_valid_signal(self):
        result = self.validator.validate(self._make_signal("IA", "A"))
        self.assertTrue(result.found_in_adms)
        self.assertTrue(result.is_valid)

    def test_invalid_signal_not_in_adms(self):
        result = self.validator.validate(self._make_signal("XYZ", "A"))
        self.assertFalse(result.found_in_adms)
        self.assertFalse(result.is_valid)

    def test_invalid_type(self):
        result = self.validator.validate(self._make_signal("IA", "X"))
        self.assertFalse(result.is_valid)
        self.assertIsNotNone(result.error_message)

    def test_ad_type(self):
        result = self.validator.validate(self._make_signal("IA", "A/D"))
        self.assertTrue(result.is_valid)
        self.assertTrue(result.found_in_adms)

    def test_empty_sigla(self):
        result = self.validator.validate(self._make_signal("", "A"))
        self.assertFalse(result.is_valid)


if __name__ == "__main__":
    unittest.main()
