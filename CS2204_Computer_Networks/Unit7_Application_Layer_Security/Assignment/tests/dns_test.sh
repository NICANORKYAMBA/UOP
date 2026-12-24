#!/usr/bin/env bash
# DNS fault-tolerance lab: one primary + one secondary authoritative server (BIND 9),
# zone transfer + NOTIFY, then a simulated hardware failure of the primary.
set -u; IMG=cs2204lab:1; NET=cs2204net
docker network create --subnet 172.30.0.0/24 $NET >/dev/null 2>&1 || true
docker rm -f ns1 ns2 client >/dev/null 2>&1
ZONE='$TTL 300
@   IN SOA ns1.corp.example. admin.corp.example. ( SERIAL 60 30 86400 300 )
    IN NS ns1.corp.example.
    IN NS ns2.corp.example.
ns1 IN A 172.30.0.11
ns2 IN A 172.30.0.12
www IN A 172.30.0.80'
OPTS='options { directory "/var/cache/bind"; recursion no; listen-on { any; }; allow-query { any; }; notify yes; };'
docker run -d --name ns1 --network $NET --ip 172.30.0.11 $IMG sleep infinity >/dev/null
docker run -d --name ns2 --network $NET --ip 172.30.0.12 $IMG sleep infinity >/dev/null
docker run -d --name client --network $NET --ip 172.30.0.50 $IMG sleep infinity >/dev/null
docker exec ns1 bash -c "echo '$OPTS zone \"corp.example\" { type primary; file \"/etc/bind/db.corp\"; allow-transfer { 172.30.0.12; }; also-notify { 172.30.0.12; }; };' > /etc/bind/named.conf
  echo '${ZONE/SERIAL/2026122401}' > /etc/bind/db.corp; named -u bind"
docker exec ns2 bash -c "echo '$OPTS zone \"corp.example\" { type secondary; file \"/var/cache/bind/db.corp\"; primaries { 172.30.0.11; }; };' > /etc/bind/named.conf; named -u bind"
docker exec client bash -c "printf 'nameserver 172.30.0.11\nnameserver 172.30.0.12\noptions timeout:1 attempts:1\n' > /etc/resolv.conf"
sleep 4
echo "== 1 both servers answer authoritatively =="
for s in 11 12; do echo -n "172.30.0.$s: "; docker exec client dig +norec +noall +answer +comments @172.30.0.$s www.corp.example | grep -oE 'flags: [a-z ]+|www.corp.example.*' | tr '\n' ' '; echo; done
for s in 11 12; do echo -n "SOA serial on 172.30.0.$s: "; docker exec client dig +short @172.30.0.$s corp.example SOA | awk '{print $3}'; done
echo "== 2 change on primary, propagation to secondary via NOTIFY =="
docker exec ns1 bash -c "sed -i 's/2026122401/2026122402/; s/172.30.0.80/172.30.0.81/' /etc/bind/db.corp; rndc-confgen -a >/dev/null 2>&1; true"
T0=$(date +%s.%N); docker exec ns1 bash -c "kill -HUP \$(pidof named)"
for i in $(seq 1 100); do S=$(docker exec client dig +short @172.30.0.12 corp.example SOA | awk '{print $3}'); [ "$S" = 2026122402 ] && break; sleep 0.1; done
echo "secondary serial $S after $(echo "$(date +%s.%N) - $T0" | bc) s (SOA refresh is 60 s, so NOTIFY did it)"
T0=$(date +%s.%N); for i in $(seq 1 20); do docker exec client getent hosts www.corp.example >/dev/null; done
echo "baseline, both servers up: mean $(echo "($(date +%s.%N) - $T0)/20" | bc -l | cut -c1-5) s per lookup (docker exec overhead included)"
echo "== 3 primary fails (container stopped) =="
docker stop -t 0 ns1 >/dev/null
echo -n "direct query to failed primary: "; docker exec client dig +tries=1 +time=1 @172.30.0.11 www.corp.example | grep -oE 'timed out|no servers could be reached' | head -1
ok=0; T0=$(date +%s.%N); for i in $(seq 1 20); do docker exec client getent hosts www.corp.example >/dev/null && ok=$((ok+1)); done
echo "stub resolver lookups with primary down: $ok/20 succeeded, mean $(echo "($(date +%s.%N) - $T0)/20" | bc -l | cut -c1-5) s each (includes 1 s timeout + docker exec overhead)"
docker exec client getent hosts www.corp.example
docker exec client bash -c "echo 'options timeout:1 attempts:1 rotate' >> /etc/resolv.conf"
T0=$(date +%s.%N); for i in $(seq 1 20); do docker exec client getent hosts www.corp.example >/dev/null; done
echo "with resolv.conf 'rotate': mean $(echo "($(date +%s.%N) - $T0)/20" | bc -l | cut -c1-5) s per lookup"
echo -n "secondary still authoritative: "; docker exec client dig +norec @172.30.0.12 www.corp.example | grep -oE 'flags: [a-z ]+'
echo "== 4 both fail =="
docker stop -t 0 ns2 >/dev/null
docker exec client getent hosts www.corp.example >/dev/null && echo "resolved" || echo "lookup FAILED: no surviving server"
docker rm -f ns1 ns2 client >/dev/null; docker network rm $NET >/dev/null
