"""parse_opc_report: a secção sem OPC (âncora sec-) não se cola ao OPC anterior."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import build_site  # noqa: E402

REPORT = '''# Anomalias NAP (2026-12-03)

| OPC (id — nome) | sites | pontos | impossíveis | suspeitos | categorias |
|---|---|---|---|---|---|
| GLPP — Galp Power OPC | 10 | 20 | 1 | 2 | sobre-potência |
| — (sem OPC no NAP) | 3 | 4 | 1 | 1 | operador em falta |

<a id="opc-GLPP"></a>

### [CRÍTICO] Potência declarada acima da física
- **Regra:** `ratio > 1.25`

<a id="sec-sem-opc-no-nap-3-sites-4-pontos"></a>

### [BAIXO] Operador em falta no NAP
- **Regra:** `operator_id` vazio
'''


class OpcReportTest(unittest.TestCase):
    def test_sem_opc_section_keeps_its_findings(self):
        with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8') as fh:
            fh.write(REPORT)
        try:
            out = build_site.parse_opc_report(fh.name)
        finally:
            os.unlink(fh.name)
        by = {o['id']: [f['title'] for f in o['findings']] for o in out['opcs']}
        self.assertEqual(by['GLPP'], ['Potência declarada acima da física'])
        self.assertEqual(by['— (sem OPC no NAP)'], ['Operador em falta no NAP'])
        anchors = {o['id']: o['anchor'] for o in out['opcs']}
        self.assertEqual(anchors, {'GLPP': 'opc-GLPP',
                                   '— (sem OPC no NAP)': 'sec-sem-opc-no-nap-3-sites-4-pontos'})


if __name__ == '__main__':
    unittest.main()
