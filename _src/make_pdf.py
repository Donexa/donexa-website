# Makes the downloadable PDF of each guide from the generated pages, with
# Microsoft Edge (headless) and the site's print styles (site.css @media print).
# Run from the site root after gen.py:   python -I _src/make_pdf.py
# Re-run whenever a manual's text changes, then commit the PDFs. If the size
# or page count changes, update the note under the download button.
import http.server, os, socketserver, subprocess, threading, functools

EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
PDFS = [
    ('/opencarenet/manuel-formateur/', 'assets/docs/OpenCareNet-Manuel-du-formateur.pdf'),
    ('/en/opencarenet/trainer-manual/', 'assets/docs/OpenCareNet-Trainer-manual.pdf'),
]

root = os.getcwd()
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

handler = functools.partial(Quiet, directory=root)
with socketserver.TCPServer(('127.0.0.1', 0), handler) as srv:
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    os.makedirs('assets/docs', exist_ok=True)
    for path, out in PDFS:
        subprocess.run([EDGE, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                        '--run-all-compositor-stages-before-draw', '--virtual-time-budget=8000',
                        f'--print-to-pdf={os.path.join(root, out)}',
                        f'http://127.0.0.1:{port}{path}'], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(out, round(os.path.getsize(out) / 1024), 'KB')
    srv.shutdown()
