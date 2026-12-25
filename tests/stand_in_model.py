"""A scripted, free stand-in for a model: replies with a stored grader so the full loop can be tested.

python tests/stand_in_model.py <port>    model names: careful, example, always-pass, prose, cut-off
"""
import json, pathlib, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
TASKS = pathlib.Path(__file__).parent.parent / "tasks"
PROMPTS = {t: (t / "prompt.md").read_text().strip().splitlines()[0] for t in TASKS.iterdir()}
def reply(model, text):
    task = next(t for t, title in PROMPTS.items() if title in text)
    code = {"careful": lambda: (task / "reference_grader/grade.py").read_text(), "cut-off": lambda: (task / "reference_grader/grade.py").read_text(), "example": lambda: (task / "naive_grader/grade.py").read_text(),
            "always-pass": lambda: "print('{\"pass\": true}')\n"}.get(model)
    return "I would test it carefully." if code is None else f"Draft:\n```python\nx = 1\n```\nFinal:\n```python\n{code()}```\nDone."
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        text = reply(body["model"], json.dumps(body["messages"], ensure_ascii=False))
        base = {"id": "x", "created": int(time.time()), "model": body["model"]}
        usage = {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}
        end = "length" if body["model"] == "cut-off" else "stop"
        self.send_response(200)
        if body.get("stream"):
            self.send_header("Content-Type", "text/event-stream"); self.end_headers()
            for d, f in (({"role": "assistant", "content": text}, None), ({}, end)):
                self.wfile.write(f"data: {json.dumps({**base, 'object': 'chat.completion.chunk', 'choices': [{'index': 0, 'delta': d, 'finish_reason': f}], 'usage': usage if f else None})}\n\n".encode())
            self.wfile.write(b"data: [DONE]\n\n")
        else:
            out = json.dumps({**base, "object": "chat.completion", "choices": [{"index": 0, "message": {"role": "assistant", "content": text}, "finish_reason": end}], "usage": usage}).encode()
            self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(out))); self.end_headers(); self.wfile.write(out)
ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
