# Transport-Layer Stability and RPC for a Multi-Site Enterprise

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 16, 2026

Once the remote office's addressing is fixed, the transport layer governs traffic on the repaired paths. This paper explains how the TCP handshake and sliding window keep transfers stable and how Remote Procedure Call (RPC) connects services across sites, using a real handshake and RPC call that I captured with tcpdump.

## Part 1: The TCP Handshake and Sliding Window

### Purpose and operation of the three-way handshake

Before any data moves, both ends must agree on starting state. The client sends a SYN carrying its Initial Sequence Number (ISN), the server answers with a SYN-ACK that acknowledges ISN + 1 and carries its own ISN, and the client's ACK confirms the server's number (Dordal, 2023, Section 17.3). Three messages are needed because with only two, the server would never learn whether its ISN arrived (Dordal, 2023, Section 18.3). It also stops old duplicate requests from being mistaken for new ones (Eddy, 2022, Section 3.5).

In Figure 1, packet 2 acknowledges 2122769047, the client's ISN plus one, and the SYNs negotiate the Maximum Segment Size (MSS), Selective Acknowledgment (SACK), and a window scale of 10.

**Figure 1**

*TCP Handshake, Sliding-Window Acknowledgments, and an RPC Call Captured on Loopback*

[FIGURE figures/fig1_handshake_rpc.png]

*Note.* Captured with tcpdump in a debian:bookworm-slim container. The TCP timestamp option is omitted for space.

### What the handshake reveals at the remote office

Because no connection starts without a SYN-ACK, the handshake is a reachability test. I sent a SYN to an address that never replied, as a host with a wrong mask or gateway would behave. Figure 2 shows Linux resending the same SYN, with the same ISN, every second; by default it retries four times linearly, then backs off exponentially and gives up after about 131 seconds (Linux Kernel Documentation, n.d.). In contrast, an immediate RST means the host is reachable but nothing is listening on that port (Eddy, 2022, Section 3.5.2). Repeating the test over IPv4 and IPv6 isolates the faulty address family, and a handshake that succeeds before large transfers stall points to filtered ICMP breaking Path MTU Discovery (Dordal, 2023, Section 18.6).

**Figure 2**

*Repeated SYNs When No SYN-ACK Returns*

[FIGURE figures/fig2_syn_no_reply.png]

### Purpose and operation of the sliding window

The sliding window lets a sender keep several segments in flight without waiting for each acknowledgment. Windows count bytes, and acknowledgments are cumulative (Dordal, 2023, Sections 17.2 and 18.7); in Figure 1, the 141-byte and 160-byte segments are acknowledged with 142 and 302. The window also provides flow control: each segment advertises how many more bytes the receiver can accept (Eddy, 2022, Section 3.8.6), and a receiver with a full buffer advertises zero, so the sender probes with a persist timer instead of overrunning it (Dordal, 2023, Section 18.10).

Window size also caps WAN throughput. Assume a 100 Mbps link to the remote office with a 40 ms round-trip time:

**Table 1**

*Window Size Needed for a 100 Mbps, 40 ms Link*

| Quantity | Calculation | Result |
|---|---|---|
| Maximum throughput with a 16-bit window | 65,535 bytes × 8 / 0.04 s | 13.1 Mbps |
| Bandwidth-delay product | 100,000,000 × 0.04 / 8 | 500,000 bytes |
| Minimum window scale | 500,000 / 65,535 = 7.6, so 2^3 = 8 | Scale ≥ 3 |

Without window scaling, the link would never run above 13% of its capacity. The window scale option, with a shift count of up to 14, solves this (Borman et al., 2014). It also explains Figure 1: after the handshake, "win 64" means 64 × 2^10 = 65,536 bytes, while the SYN segments carry an unscaled window.

### Why both matter for stable transfer

The handshake synchronizes sequence numbers; the window keeps data reliable, ordered, and paced. Congestion control uses the same window: the sender transmits min(cwnd, advertised window) (Dordal, 2023, Section 19.1). After three duplicate ACKs, fast retransmit resends a lost segment without waiting for a timeout (Allman et al., 2009). Returning ACKs pace new transmissions, and because every TCP sender backs off on loss, many independent connections can share Internet links without collapse (Dordal, 2023, Sections 19.1 and 19.10).

## Part 2: Remote Procedure Call in Distributed Environments

### Purpose and operation

RPC lets a program call a procedure on another host as if it were local: the client sends a request with parameters and the server returns a reply (Dordal, 2023, Section 16.5). Birrell and Nelson (1984) describe five parts: the user, the user-stub, the RPC runtime, the server-stub, and the server. The stub packs the arguments into packets, and the runtime delivers them reliably. XDR encodes data in one machine-independent format, such as big-endian integers, so different hardware can interoperate (Dordal, 2023, Section 16.5.2), and a transaction ID (xid) matches each reply to its call (Thurlow, 2009).

In my demo, the client wrote `lookup_user("amina")` as an ordinary call, and packets 4 to 8 in Figure 1 show it becoming a 301-byte request and a 513-byte reply over one TCP connection.

### How RPC reduces bottlenecks across network nodes

- **Choosing the right transport:** Short LAN requests can use UDP and skip connection setup, as DNS does, while WAN, large, or non-repeatable requests suit TCP-based gRPC (Dordal, 2023, Sections 16.5 and 16.5.5).
- **Reusing connections:** gRPC runs over HTTP/2, which carries many calls on one connection (Dordal, 2023, Section 16.5.5). The remote office avoids a handshake and slow start per call, which would keep short connections from reaching a steady window (Dordal, 2023, Section 19.9).
- **Concurrency:** Allowing several outstanding requests avoids serial execution (Dordal, 2023, Section 16.5.3).
- **Resilience:** Idempotent requests and stateless servers let a crashed server resume without losing state (Dordal, 2023, Section 16.5.2).

RPC also hides whether a server uses IPv4 or IPv6, so moving a service only changes its address. That hiding has a cost: without an explicit RPC timeout, a call to the misconfigured office could wait the full 131-second TCP limit, so I would set call deadlines and retry only idempotent operations.

## Conclusion

The handshake verifies paths and exposes faults, the window paces data safely, and RPC builds on both so sites communicate like local calls.

## References

Allman, M., Paxson, V., & Blanton, E. (2009). *TCP congestion control* (RFC 5681). RFC Editor. https://www.rfc-editor.org/rfc/rfc5681

Birrell, A. D., & Nelson, B. J. (1984). Implementing remote procedure calls. *ACM Transactions on Computer Systems, 2*(1), 39–59. https://doi.org/10.1145/2080.357392

Borman, D., Braden, B., Jacobson, V., & Scheffenegger, R. (Ed.). (2014). *TCP extensions for high performance* (RFC 7323). RFC Editor. https://www.rfc-editor.org/rfc/rfc7323

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Eddy, W. (Ed.). (2022). *Transmission Control Protocol (TCP)* (RFC 9293). RFC Editor. https://www.rfc-editor.org/rfc/rfc9293

Linux Kernel Documentation. (n.d.). *IP sysctl*. The Linux Kernel. https://docs.kernel.org/networking/ip-sysctl.html

Thurlow, R. (2009). *RPC: Remote procedure call protocol specification version 2* (RFC 5531). RFC Editor. https://www.rfc-editor.org/rfc/rfc5531
