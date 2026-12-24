#!/usr/bin/env python3
"""Tiny HTTP app used to reproduce and fix a slow endpoint.
MODE=slow  : unindexed query, no cache, no compression
MODE=fast  : index on customer_id, 30 s in-process cache, gzip
"""
import gzip, json, os, sqlite3, time, random
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

DB = os.environ.get("DB", "/tmp/cs2204_orders.db")
MODE = os.environ.get("MODE", "slow")
PORT = int(os.environ.get("PORT", "8081"))

def build():
    if os.path.exists(DB): os.remove(DB)
    c = sqlite3.connect(DB); random.seed(7)
    c.execute("CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INT, item TEXT, amount REAL, created TEXT)")
    c.executemany("INSERT INTO orders(customer_id,item,amount,created) VALUES(?,?,?,?)",
        ((random.randint(1, 5000), "item-%d" % random.randint(1, 900), round(random.uniform(1, 500), 2), "2026-12-%02d" % random.randint(1, 24)) for _ in range(1_000_000)))
    c.commit(); c.close()

CACHE = {}
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query); cid = int(q.get("customer", ["42"])[0])
        key = cid; hit = MODE == "fast" and key in CACHE and time.time() - CACHE[key][0] < 30
        if hit: body = CACHE[key][1]
        else:
            c = sqlite3.connect(DB)
            rows = c.execute("SELECT id,item,amount,created FROM orders WHERE customer_id=? ORDER BY created DESC", (cid,)).fetchall()
            c.close()
            body = json.dumps([dict(id=r[0], item=r[1], amount=r[2], created=r[3]) for r in rows]).encode()
            if MODE == "fast": CACHE[key] = (time.time(), body)
        gz = MODE == "fast" and "gzip" in self.headers.get("Accept-Encoding", "")
        if gz: body = gzip.compress(body)
        self.send_response(200); self.send_header("Content-Type", "application/json")
        if gz: self.send_header("Content-Encoding", "gzip")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["build"]: build()
    elif sys.argv[1:] == ["index"]:
        c = sqlite3.connect(DB); c.execute("CREATE INDEX IF NOT EXISTS idx_orders_customer ON orders(customer_id, created)"); c.commit()
    else: ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
