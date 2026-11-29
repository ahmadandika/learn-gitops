import os
import psycopg2
from http.server import HTTPServer, BaseHTTPRequestHandler

def koneksi():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        user="postgres",
        password=os.environ.get("DB_PASSWORD", ""),
        dbname="postgres",
    )

class Menu(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            conn = koneksi()
            cur = conn.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS menu (nama TEXT)")
            cur.execute("SELECT nama FROM menu")
            daftar = "".join(f"<li>{r[0]}</li>" for r in cur.fetchall())
            conn.commit()
            conn.close()
            isi = f"<h1>{os.environ.get('JUDUL', 'Menu')}</h1><p>Versii CI/CD</p><ul>{daftar}</ul>"
            self.send_response(200)
        except Exception as e:
            isi = f"<h1>Database error</h1><p>{e}</p>"
            self.send_response(500)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(isi.encode())

HTTPServer(("0.0.0.0", 8000), Menu).serve_forever()