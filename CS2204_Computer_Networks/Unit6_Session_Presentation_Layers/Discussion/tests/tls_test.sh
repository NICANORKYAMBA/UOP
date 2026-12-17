#!/bin/bash
openssl s_server -accept 8443 -cert c.pem -key k.pem -tls1_3 -www >srv.log 2>&1 &
SP=$!; sleep 1
printf 'GET / HTTP/1.0\r\n\r\n' | openssl s_client -connect 127.0.0.1:8443 -tls1_3 -sess_out sess.pem -ign_eof > full.log 2>&1
printf 'GET / HTTP/1.0\r\n\r\n' | openssl s_client -connect 127.0.0.1:8443 -tls1_3 -sess_in sess.pem -ign_eof > resume.log 2>&1
kill $SP
for f in full.log resume.log; do echo "== $f"; grep -E "^(New|Reused)|Protocol *:|Server Temp Key|Peer signature type|Resumption PSK|TLS session ticket lifetime|^Certificate chain|Verify return code" $f; done
