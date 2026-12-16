import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analisar, DEMO
from .web import pagina

class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        corpo = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("content-type", "application/json; charset=utf-8")
        self.send_header("content-length", str(len(corpo))); self.end_headers(); self.wfile.write(corpo)
    def do_GET(self):
        if self.path == "/api/health": self._json(200, {"ok": True, "agente": "ara297", "porta": 2970})
        elif self.path == "/api/demo": self._json(200, analisar(DEMO))
        elif self.path in ("/", "/index.html"):
            corpo = pagina().encode()
            self.send_response(200); self.send_header("content-type", "text/html; charset=utf-8")
            self.send_header("content-length", str(len(corpo))); self.end_headers(); self.wfile.write(corpo)
        else: self._json(404, {"erro": "rota não encontrada"})
    def do_POST(self):
        if self.path != "/api/analisar": return self._json(404, {"erro": "rota não encontrada"})
        try:
            tamanho = min(int(self.headers.get("content-length", 0)), 1_000_000)
            self._json(200, analisar(json.loads(self.rfile.read(tamanho) or b"{}")))
        except Exception as e:
            self._json(400, {"erro": str(e)})
    def log_message(self, *args): pass

def serve():
    print("ARA 297 em http://127.0.0.1:2970 (só nesta máquina)")
    ThreadingHTTPServer(("127.0.0.1", 2970), Handler).serve_forever()
