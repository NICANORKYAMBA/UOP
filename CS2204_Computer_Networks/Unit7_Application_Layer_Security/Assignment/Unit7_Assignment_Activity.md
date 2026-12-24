# Application-Layer Reliability, Performance, and Security for an Enterprise Upgrade

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 30, 2026

The conglomerate's review covers four application-layer services: name resolution, web performance, network monitoring, and intrusion detection. Since the scenario does not describe the current setup, I assume a common starting point: one authoritative DNS server at headquarters, a single web application backed by a relational database, SNMP monitoring of devices, and workloads split between an on-premises data center and a public cloud. To provide evidence rather than claims alone, I built small test labs in Docker containers and measured each problem before and after the fix. The scripts and raw output are kept with this paper.

## Part 1: DNS Fault Tolerance

### Evaluation of the existing architecture

A single authoritative server is a single point of failure. If its hardware, power, or uplink fails, every name in the zone stops resolving, even though the web servers are healthy. RFC 2182 states that the DNS specification requires at least two servers for every zone and recommends three for most organisations (Elz et al., 1997, Section 5). It also requires secondaries to be placed in "topologically and geographically dispersed locations" so that one event cannot disable them all (Elz et al., 1997, Section 3). Two servers in the same rack would meet the count but not the intent. There is also a second, less visible weak point: internal clients usually rely on one recursive resolver, so its failure breaks resolution even if the authoritative servers are fine.

### Proposed measures

1. **Primary plus at least two secondaries in different sites and networks.** The secondaries hold full copies of the zone through zone transfer, so any one of them can answer authoritatively.
2. **NOTIFY for fast synchronisation.** With NOTIFY, the primary tells the secondaries when the zone changes instead of waiting for the SOA refresh timer (Vixie, 1996). This keeps all copies consistent.
3. **A third-party or anycast secondary.** Hosting one secondary with a provider on a different network protects against the loss of the company's own internet connection.
4. **Redundant recursive resolvers behind a health-checked address.** Clients then do not have to wait through timeouts on a dead server, a cost the lab below makes visible.
5. **Monitoring of SOA serials.** RFC 2182 explains that stale secondaries can be found by querying their SOA after the refresh period (Elz et al., 1997, Section 7); an alert on a mismatch catches broken transfers early.

### Evidence from the lab

I ran BIND 9 as a primary (ns1) and a secondary (ns2), with a client whose resolver listed both servers with a one-second timeout. Table 1 summarises the results.

**Table 1**

*DNS Failover Test With One Primary and One Secondary (BIND 9)*

| Step | Result |
|---|---|
| Both servers queried | Both answered with the authoritative-answer flag and serial 2026122401 |
| Record changed on primary | Secondary reached the new serial 0.39 s later (SOA refresh was 60 s) |
| Lookups, both servers up | 0.09 s mean per lookup |
| Primary stopped | 20 of 20 lookups succeeded through the secondary, but at 2.08 s each |
| Primary stopped, resolver option "rotate" | 1.06 s mean per lookup |
| Both servers stopped | Lookup failed |

*Note.* Times include about 0.08 s of container overhead per lookup.

The results support the proposal in three ways. First, the secondary kept the service available through a complete primary failure, and NOTIFY kept it current in under half a second. Second, availability was not free: each lookup paid about two seconds, which matches two one-second timeouts: the client tried the dead server first for each query it sent. This is why measure 4, local caching resolvers behind a health-checked address, matters for user experience. Third, when both servers were down nothing worked, which shows why the secondaries must not share a site or a network with the primary.

## Part 2: HTTP Performance Bottlenecks

### Monitoring approach

Slow responses can come from any layer, so I analysed them in order from the network to the database:

- **Network latency:** the curl timing breakdown separates connection time from time to first byte (TTFB). A high connect time points to the network; a high TTFB with a fast connect points to the server.
- **Application under load:** a load test with ApacheBench (400 requests, 20 at a time) gives throughput and latency percentiles. The 95th and 99th percentiles show the delays real users feel, which an average hides.
- **Database queries:** EXPLAIN QUERY PLAN shows whether a query uses an index or scans the whole table.
- **Client-side rendering:** browser developer tools (the network waterfall and a Lighthouse report) reveal slow scripts and large assets. My endpoint returns JSON, so I measured payload size instead.

I reproduced a typical slow endpoint: a Python web service that returns one customer's orders from a table of one million rows.

### Root causes and fixes

**Table 2**

*Performance of the Orders Endpoint Before and After Each Fix*

| Stage | Query plan | Requests/s | Median (ms) | 95th percentile (ms) | Bytes per response |
|---|---|---|---|---|---|
| Baseline | Full table scan plus temporary sort | 113 | 151 | 236 | 15,371 |
| Composite index on (customer_id, created) | Index search | 279 | 36 | 87 | 15,371 |
| Index plus 30 s cache plus gzip | Index search | 3,092 | 2 | 3 | 2,574 |

*Note.* Connect time stayed at about 0.1 ms in all stages, so the network was not the cause.

With connect time near 0.1 ms but TTFB at 38 ms, the delay was inside the server, and the query plan showed the root cause: every request scanned all one million rows and then sorted the matches. A composite index that matches both the filter and the sort order removed the scan and more than doubled throughput. Caching repeated responses then removed most of the database work, which is the purpose RFC 9111 gives for caches: to reduce response time and bandwidth on repeated requests (Fielding et al., 2022, Section 1). Gzip cut each response by 83%, which helps users on slow mobile links most.

One problem remained after the index alone: the 99th percentile was still above one second. Because the median was fast, this tail suggests contention when each request opens its own database connection. I would therefore also prescribe connection pooling, HTTP caching headers so that browsers and a CDN can reuse responses, and horizontal scaling behind a load balancer for traffic peaks.

## Part 3: Experiment on SNMP-Based Monitoring

### Design

Dordal (2023, Section 26.13) describes a network management station as software that regularly polls each device. I built one manager (this host) and one monitored server (the agent) running net-snmp, with a peer device on the other side of the link where I injected faults using the Linux traffic controller. I made three design choices from the course reading:

- **SNMPv3 with authPriv**, which adds authentication and encryption to every message (Dordal, 2023, Section 27.3). By contrast, SNMPv1 community strings are sent unencrypted and can be sniffed (Dordal, 2023, Section 26.11).
- **64-bit counters (ifHCInOctets).** The original 32-bit octet counters can wrap in 34 seconds at 1 Gbps, so a five-minute poll would miss wraps (Dordal, 2023, Section 26.10).
- **An active probe published through SNMP.** Interface counters measure volume but not loss or delay, so the agent runs a 20-packet ping to the peer and exposes the loss and round-trip time (RTT) through the NET-SNMP-EXTEND-MIB.

The manager polled about every six seconds through five phases.

### Results

**Figure 1**

*SNMPv3 Polls Across Five Test Phases*

[FIGURE figures/fig1_snmp_polls.png]

*Note.* The inbound rate is calculated from changes in ifHCInOctets between polls. Loss and RTT come from the agent's probe.

**Table 3**

*Anomalies Injected and What SNMP Reported*

| Phase | Injected fault | SNMP reading (mean of 4 polls) | Detected? |
|---|---|---|---|
| Baseline | None | 0.00 Mbit/s, 0% loss, 0.08 ms RTT | Normal |
| Congestion | Bulk transfer into a 20 Mbit/s shaper | 19.9 Mbit/s flat at the limit, RTT up to 46.3 ms | Yes |
| Packet loss | 15% random loss | 12.5% loss (10 to 15% per poll) | Yes |
| Latency spike | 150 ms added delay | 149.8 ms mean RTT, 169.9 ms maximum | Yes |
| Recovered | Faults removed | 0% loss, 0.08 ms RTT | Normal |

Each anomaly left a distinct signature: congestion appeared as throughput pinned at the link's capacity together with rising RTT as packets queued, loss appeared without any RTT change, and latency appeared without loss. This lets an operator diagnose the problem, not only detect it. The SNMP requests themselves took 11 to 14 ms throughout, so the monitoring did not slow down even while it reported the faults.

### Limitations

The experiment also exposed limits that Dordal (2023, Section 26.14) notes. Each reading is an average over the polling interval, so a burst lasting one second inside a six-second interval would be smoothed away. The 20-probe test can measure loss only in 5% steps, which is why 15% loss read as 10% in two polls. SNMP also runs over UDP, so polls can be lost on the very link that is failing. For the conglomerate's core links, I would combine SNMPv3 polling for inventory and long-term trends with streaming telemetry such as gNMI for sub-second detail (Dordal, 2023, Section 26.14).

## Part 4: NIDS and HIDS Deployment in a Hybrid Cloud

NIST recommends that most environments combine network-based and host-based detection (Scarfone & Mell, 2007). The two complement each other: a NIDS sees traffic between many hosts, while a HIDS sees what happens on one host, including its logs, processes, file changes, and configuration (Scarfone & Mell, 2007).

### NIDS strategy

- **On-premises edge:** an inline sensor at the internet edge, where traffic must pass through it, so that known attacks can be blocked (Scarfone & Mell, 2007).
- **On-premises core:** passive sensors on network taps between the data center and the cloud link. Taps are preferred over switch spanning ports, because a spanning port under heavy load may not see all traffic (Scarfone & Mell, 2007).
- **Cloud:** physical taps are not possible in a public cloud, so traffic is copied with VPC Traffic Mirroring. Mirroring sends a copy of a network interface's traffic to monitoring appliances, which can run as a fleet behind a load balancer and use filters to mirror only traffic of interest (Amazon Web Services, n.d.). This lets the sensor capacity scale with the cloud workload.

### HIDS strategy

- **Agents on every server and virtual machine,** built into the standard machine images so that new cloud instances are protected from their first boot.
- **Encrypted traffic:** most traffic is TLS-encrypted, which hides the payload from a NIDS. A host agent sees the data after decryption, so for encrypted services the HIDS provides the deeper inspection.
- **File-integrity and log monitoring** on critical systems such as the DNS servers from Part 1, so that an unauthorised change to a zone file raises an alert.

### Integration and tuning

All sensors and agents should report over encrypted channels to one central log and analysis platform (Scarfone & Mell, 2007), so that an alert from the cloud can be linked to on-premises events. Combining signature detection for known attacks with anomaly detection based on normal baselines covers both known and new threats. Sensors should first run in alert-only mode while rules are tuned to reduce false positives.

## Conclusion

The tests turned each recommendation into a measured result: a secondary DNS server survived a complete primary failure, three fixes raised web throughput from 113 to 3,092 requests per second, and SNMPv3 polling distinguished congestion, loss, and latency within the limits of its polling interval. Network and host sensors together close the gaps each would leave alone.

## References

Amazon Web Services. (n.d.). *What is Traffic Mirroring?* Amazon Virtual Private Cloud documentation. https://docs.aws.amazon.com/vpc/latest/mirroring/what-is-traffic-mirroring.html

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Elz, R., Bush, R., Bradner, S., & Patton, M. (1997). *Selection and operation of secondary DNS servers* (RFC 2182). RFC Editor. https://www.rfc-editor.org/rfc/rfc2182

Fielding, R., Nottingham, M., & Reschke, J. (Eds.). (2022). *HTTP caching* (RFC 9111). RFC Editor. https://www.rfc-editor.org/rfc/rfc9111

Scarfone, K., & Mell, P. (2007). *Guide to intrusion detection and prevention systems (IDPS)* (NIST Special Publication 800-94). National Institute of Standards and Technology. https://csrc.nist.gov/pubs/sp/800/94/final

Vixie, P. (1996). *A mechanism for prompt notification of zone changes (DNS NOTIFY)* (RFC 1996). RFC Editor. https://www.rfc-editor.org/rfc/rfc1996
