import json
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

MESSAGE = os.environ.get('MESSAGE', 'Bienvenue')
DB_PATH = os.environ.get('DB_PATH', '/data/compteur.db')


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as db:
        db.execute('CREATE TABLE IF NOT EXISTS visites (id INTEGER PRIMARY KEY, total INTEGER)')
        db.execute('INSERT OR IGNORE INTO visites (id, total) VALUES (1, 0)')


def incrementer():
    with sqlite3.connect(DB_PATH) as db:
        db.execute('UPDATE visites SET total = total + 1 WHERE id = 1')
        return db.execute('SELECT total FROM visites WHERE id = 1').fetchone()[0]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            self.repondre(200, {'statut': 'ok'})
        elif self.path == '/api/visites':
            self.repondre(200, {'message': MESSAGE, 'visites': incrementer()})
        else:
            self.repondre(404, {'erreur': 'introuvable'})

    def repondre(self, code, donnees):
        corps = json.dumps(donnees).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)


if __name__ == '__main__':
    init_db()
    HTTPServer(('0.0.0.0', 5000), Handler).serve_forever()
