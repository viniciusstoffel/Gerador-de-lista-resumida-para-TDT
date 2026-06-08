import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import unittest
from app.core.matcher import Matcher


class TestMatcher(unittest.TestCase):
    def setUp(self):
        self.adms_siglas = {"IA", "IB", "XCBR", "DJF1"}
        self.adms_names = {"IA": "CORRENTE FASE A"}
        self.de_para = {"OLD_SIGLA": "IA", "ANTIGO": "XCBR"}
        self.matcher = Matcher(self.adms_siglas, self.adms_names, self.de_para)

    def test_find_exact_match(self):
        result = self.matcher.find_match("IA")
        self.assertEqual(result, "IA")

    def test_find_mapped_match(self):
        result = self.matcher.find_match("OLD_SIGLA")
        self.assertEqual(result, "IA")

    def test_no_match(self):
        result = self.matcher.find_match("NAO_EXISTE")
        self.assertIsNone(result)

    def test_get_adms_name(self):
        name = self.matcher.get_adms_name("IA")
        self.assertEqual(name, "CORRENTE FASE A")


class TestMatcherAD(unittest.TestCase):
    def setUp(self):
        self.adms_siglas = {"TR1", "XCBR"}
        self.adms_names = {}
        self.de_para = {}
        self.matcher = Matcher(self.adms_siglas, self.adms_names, self.de_para)

    def _make_signal(self, sigla, tipo, modulo="AL"):
        from app.models.signal import Signal
        return Signal(
            sheet_name="Test", row=1, utilizado="SIM",
            subestacao="IMA", modulo=modulo, equipamento="DJ",
            tipo=tipo, descricao="Teste", sigla=sigla, nome="Nome",
        )

    def test_ad_detected(self):
        signals = [self._make_signal("TR1", "A/D")]
        pairs = self.matcher.detect_pair(signals)
        self.assertEqual(len(pairs), 1)
        disc, cmd = pairs[0]
        self.assertIsNotNone(disc)
        self.assertTrue(disc.is_ad)
        self.assertIsNone(cmd)

    def test_ad_with_command(self):
        signals = [
            self._make_signal("XCBR", "A/D"),
            self._make_signal("XCBR", "C"),
        ]
        pairs = self.matcher.detect_pair(signals)
        self.assertEqual(len(pairs), 1)
        disc, cmd = pairs[0]
        self.assertIsNotNone(disc)
        self.assertTrue(disc.is_ad)
        self.assertIsNotNone(cmd)
        self.assertTrue(cmd.is_command)

    def test_ad_unpaired_command(self):
        signals = [
            self._make_signal("XCBR", "A/D"),
            self._make_signal("DJF1", "C"),
        ]
        pairs = self.matcher.detect_pair(signals)
        disc, cmd = pairs[0]
        self.assertIsNotNone(disc)
        self.assertTrue(disc.is_ad)
        self.assertIsNone(cmd)
        _, orphan = pairs[1]
        self.assertIsNotNone(orphan)
        self.assertTrue(orphan.is_command)


if __name__ == "__main__":
    unittest.main()
