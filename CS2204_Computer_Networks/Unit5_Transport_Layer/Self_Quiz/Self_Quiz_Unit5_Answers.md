# CS 2204 Unit 5: Self-Quiz Answers

1. **Providing support for RPC mechanisms.** The RPC runtime handles packet transmission, retransmission and reply matching between the client and server stubs (Birrell & Nelson, 1984).
2. **To adjust the congestion window.** ssthresh marks where cwnd stops doubling (slow start) and switches to linear growth (congestion avoidance); after a loss it is set to cwnd/2 (Dordal, 2023, Section 19.2.2).
3. **Fast Recovery.** Three duplicate ACKs trigger fast retransmit, and TCP Reno then enters Fast Recovery instead of slow start (Dordal, 2023, Sections 19.3 and 19.4).
4. **Maximum data that can be transmitted** (without waiting for an acknowledgment).
5. **Sequential data transmission.**
