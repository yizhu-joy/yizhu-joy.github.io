"""Run locally with Python 3 to preview the album."""
import http.server, json, pathlib, webbrowser
root = pathlib.Path(__file__).resolve().parent
class Preview(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,directory=str(root),**kwargs)
    def do_GET(self):
        if self.path.split('?')[0] != '/photos.json':
            return super().do_GET()
        data=json.dumps([p.name for p in (root/'img').iterdir() if p.is_file() and not p.is_symlink()]).encode()
        self.send_response(200)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
if __name__=='__main__':
    with http.server.ThreadingHTTPServer(('127.0.0.1',0), Preview) as server:
        url='http://127.0.0.1:%d/' % server.server_port
        print(url,flush=True)
        webbrowser.open(url)
        try: server.serve_forever()
        except KeyboardInterrupt: pass
