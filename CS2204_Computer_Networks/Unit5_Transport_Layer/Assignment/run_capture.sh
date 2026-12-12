#!/bin/sh
# Runs inside a throwaway debian:bookworm-slim container.
set -e
apt-get update -qq >/dev/null && apt-get install -y -qq tcpdump python3 iproute2 >/dev/null 2>&1
echo "=== Test 1: TCP handshake, sliding window and RPC call on loopback ==="
tcpdump -i lo -nn -c 10 'tcp port 8000' > /out/cap1.txt 2>/dev/null &
sleep 2
python3 /demo/rpc_demo.py
sleep 2
echo "=== Test 2: SYN to an address with no route back (addressing fault) ==="
tcpdump -i eth0 -nn -c 5 'tcp[tcpflags] & tcp-syn != 0 and host 10.99.99.99' > /out/cap2.txt 2>/dev/null &
sleep 2
python3 - <<'PY'
import socket, time
s = socket.socket(); s.settimeout(10); t = time.time()
try:
    s.connect(("10.99.99.99", 443))
except Exception as e:
    print(f"connect() failed after {time.time()-t:.1f} s: {e!r}")
PY
sleep 1
echo "--- capture 1 ---"; cat /out/cap1.txt
echo "--- capture 2 ---"; cat /out/cap2.txt
