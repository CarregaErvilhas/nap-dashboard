"""Unit tests for scripts/text_norm.py."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
import text_norm  # noqa: E402


class TestTextNorm(unittest.TestCase):
    def test_norm_key(self):
        self.assertEqual(text_norm.norm_key('Alpitronic HYC_300'), 'alpitronichyc300')
        self.assertEqual(text_norm.norm_key('Alpitronic.HYC300'), 'alpitronichyc300')
        self.assertEqual(text_norm.norm_key(None), '')
        self.assertEqual(text_norm.norm_key(''), '')
        self.assertEqual(text_norm.norm_key(12345), '12345')

    def test_norm_ascii(self):
        self.assertEqual(text_norm.norm_ascii('  Énergie & Mobilidade  '), 'energiemobilidade')
        self.assertEqual(text_norm.norm_ascii('Galp Power, S.A.'), 'galppowersa')
        self.assertEqual(text_norm.norm_ascii(None), '')

    def test_norm_legal_name(self):
        self.assertEqual(text_norm.norm_legal_name('Galp Power, S.A.'), 'galppower')
        self.assertEqual(text_norm.norm_legal_name('E-Mobilidade Unipessoal, Lda.'), 'emobilidade')
        self.assertEqual(text_norm.norm_legal_name('Sociedade de Serviços, SA'), 'deservicos')
        self.assertEqual(text_norm.norm_legal_name('Example Ltd.'), 'example')
        self.assertEqual(text_norm.norm_legal_name(None), '')


if __name__ == '__main__':
    unittest.main()
