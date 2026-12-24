#!/usr/bin/env bash
# SNMPv3 (authPriv) monitoring lab. agent = monitored server running net-snmp; peer = the
# device on the other end of the link, where tc injects congestion, loss and delay.
# The manager is this host, polling every 5 s with snmpget.
set -u; IMG=cs2204lab:1; NET=cs2204net; A=172.30.0.21; P=172.30.0.22
docker network create --subnet 172.30.0.0/24 $NET >/dev/null 2>&1 || true
docker rm -f agent peer >/dev/null 2>&1
docker run -d --name agent --network $NET --ip $A $IMG sleep infinity >/dev/null
docker run -d --name peer --cap-add NET_ADMIN --network $NET --ip $P $IMG sleep infinity >/dev/null
docker exec agent bash -c "cat > /usr/local/bin/pingpeer.sh <<'S'
#!/bin/sh
ping -c 20 -i 0.2 -W 1 -q $P | awk -F'[ /%,]+' '/packet loss/{for(i=1;i<=NF;i++) if(\$i==\"packet\") print \"loss_pct=\"\$(i-1)} /rtt/{print \"rtt_avg_ms=\"\$8\" rtt_max_ms=\"\$9}'
S
chmod +x /usr/local/bin/pingpeer.sh
printf 'agentAddress udp:161\ncreateUser monitor SHA monitorAuthPass1 AES monitorPrivPass1\nrouser monitor priv\nextend pingpeer /usr/local/bin/pingpeer.sh\n' > /etc/snmp/snmpd.conf
snmpd -Lf /tmp/snmpd.log -C -c /etc/snmp/snmpd.conf"
docker exec agent sh -c "nc -l -k -p 5001 > /dev/null &"
sleep 3
V3="-v3 -l authPriv -u monitor -a SHA -A monitorAuthPass1 -x AES -X monitorPrivPass1 -t 6 -r 0"
IDX=$(snmpwalk $V3 -On $A 1.3.6.1.2.1.2.2.1.2 | grep -i eth0 | sed -E 's/.*\.([0-9]+) = .*/\1/')
echo "agent eth0 ifIndex=$IDX (SNMPv3 authPriv: SHA authentication, AES privacy)"
IN=1.3.6.1.2.1.31.1.1.1.6.$IDX   # ifHCInOctets (Counter64)
EXT=1.3.6.1.4.1.8072.1.3.2.3.1.2.8.112.105.110.103.112.101.101.114   # nsExtendOutputFull."pingpeer"
poll() { # $1 phase label, 4 polls 6 s apart
  local prev=$(snmpget $V3 -Oqv $A $IN) pt=$(date +%s.%N)
  for k in 1 2 3 4; do sleep 6
    local t0=$(date +%s.%N); local cur=$(snmpget $V3 -Oqv $A $IN 2>/dev/null); local t1=$(date +%s.%N)
    local ext=$(snmpget $V3 -Oqv $A $EXT 2>/dev/null | tr -d '"' | tr '\n' ' ')
    if [ -z "$cur" ]; then echo "$1 poll$k: SNMP request timed out"; continue; fi
    printf "%-11s poll%d: in_rate=%6.2f Mbit/s  snmp_rtt=%4.0f ms  %s\n" "$1" $k \
      "$(echo "($cur-$prev)*8/($t1-$pt)/1000000" | bc -l)" "$(echo "($t1-$t0)*1000" | bc -l)" "$ext"
    prev=$cur; pt=$t1; done; }
poll baseline
docker exec peer tc qdisc add dev eth0 root tbf rate 20mbit burst 32kbit latency 400ms
docker exec -d peer sh -c "cat /dev/zero | nc $A 5001"
poll congestion
docker exec peer sh -c "pkill nc; tc qdisc del dev eth0 root"
docker exec peer tc qdisc add dev eth0 root netem loss 15%
poll loss15
docker exec peer tc qdisc change dev eth0 root netem delay 150ms 20ms
poll latency
docker exec peer tc qdisc del dev eth0 root
poll recovered
docker rm -f agent peer >/dev/null; docker network rm $NET >/dev/null
