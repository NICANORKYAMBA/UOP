#!/usr/bin/env bash
# Reproduce the slow endpoint, then measure each fix. Output -> http_results.txt
set -e; cd "$(dirname "$0")"; export DB=/tmp/cs2204_orders.db
python3 http_app.py build
run() { # $1 label
  echo "== $1 =="
  sqlite3 $DB "EXPLAIN QUERY PLAN SELECT id,item,amount,created FROM orders WHERE customer_id=42 ORDER BY created DESC;" | sed 's/^/plan: /'
  curl -s -o /dev/null -H 'Accept-Encoding: gzip' -w 'curl: connect=%{time_connect}s ttfb=%{time_starttransfer}s total=%{time_total}s bytes=%{size_download}\n' "http://127.0.0.1:8081/orders?customer=42"
  ab -q -n 400 -c 20 -H 'Accept-Encoding: gzip' "http://127.0.0.1:8081/orders?customer=42" | grep -E "Requests per second|Time per request.*\(mean\)|Total transferred|^  50%|^  95%|^  99%"
}
MODE=slow python3 http_app.py & P=$!; sleep 1; run "1 baseline: no index, no cache, no gzip"; kill $P; wait $P 2>/dev/null || true
python3 http_app.py index
MODE=slow python3 http_app.py & P=$!; sleep 1; run "2 after composite index (customer_id, created)"; kill $P; wait $P 2>/dev/null || true
MODE=fast python3 http_app.py & P=$!; sleep 1; run "3 index + 30 s cache + gzip"; kill $P; wait $P 2>/dev/null || true
rm -f $DB
