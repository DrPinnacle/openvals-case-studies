from http.server import BaseHTTPRequestHandler,HTTPServer
import json
from study import detect
class Handler(BaseHTTPRequestHandler):
 def do_POST(self):
  try:
   if self.path!='/detect':self.send_error(404);return
   n=int(self.headers['Content-Length']); assert 0<n<=65536
   e=json.loads(self.rfile.read(n)); assert e['approval'] in ('approved','unapproved','unknown'); assert all(e[k] in (0,1) for k in ('domain','signature','process','dlp')); b=json.dumps(detect(e)).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(b)
  except (ValueError,KeyError,TypeError,AssertionError):self.send_error(400)
if __name__=='__main__':HTTPServer(('127.0.0.1',8055),Handler).serve_forever()
