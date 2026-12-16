import json, sys, threading, unittest, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from futuro_comunidades.core import analisar, DEMO, mascarar_segredos, relatorio, grafico_svg, viabilidade
from futuro_comunidades.server import Handler
from http.server import ThreadingHTTPServer

class Nucleo(unittest.TestCase):
    def test_demo_totais(self):
        a = analisar(DEMO)
        self.assertEqual(a["total"], 8); self.assertEqual(a["participantes"], 505)
        self.assertEqual(a["sinais"], 64)
    def test_ranking_ordenado(self):
        v = [r["viabilidade"] for r in analisar(DEMO)["ranking"]]
        self.assertEqual(v, sorted(v, reverse=True))
    def test_cenarios_rotulados_ficticios(self):
        for r in analisar(DEMO)["ranking"]:
            self.assertEqual([c["rotulo"] for c in r["cenarios"]], ["conservador", "base", "ousado"])
            self.assertIn("fictício", r["cenarios"][0]["natureza"])
    def test_viabilidade_pune_custo(self):
        base = {"nome": "X", "tema": "t", "participantes": 50, "adesao": 80, "custoMensal": 50, "sinais": 8}
        self.assertGreater(viabilidade(base), viabilidade({**base, "custoMensal": 3000}))
    def test_mascara_segredo(self):
        self.assertNotIn("abc123", mascarar_segredos("token=abc123"))
        self.assertNotIn("exemplo-ficticio-456", relatorio(analisar(DEMO)))
    def test_validacao(self):
        with self.assertRaises(ValueError):
            analisar({"experimentos": [{"nome": "X", "tema": "t", "adesao": 120}]})
    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("ARA 297", grafico_svg())

class Servidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.base = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
    @classmethod
    def tearDownClass(cls): cls.srv.shutdown()
    def test_health(self):
        with urllib.request.urlopen(self.base + "/api/health") as r:
            self.assertEqual(json.load(r), {"ok": True, "agente": "ara297", "porta": 2970})
    def test_demo_e_pagina(self):
        with urllib.request.urlopen(self.base + "/api/demo") as r:
            self.assertEqual(json.load(r)["total"], 8)
        with urllib.request.urlopen(self.base + "/") as r:
            self.assertIn("Futuro das Comunidades", r.read().decode())
    def test_post(self):
        req = urllib.request.Request(self.base + "/api/analisar", data=json.dumps(DEMO).encode(),
                                     headers={"content-type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.load(r)["participantes"], 505)

if __name__ == "__main__":
    unittest.main()
