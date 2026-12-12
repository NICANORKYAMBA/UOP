# TCP, UDP, and Congestion on a Busy Campus Network

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 16, 2026

## Matching TCP and UDP to Campus Applications

TCP is connection-oriented: it opens with a handshake that costs one round trip, then delivers every byte in order, retransmitting losses and slowing down when the network is congested (Dordal, 2023, Sections 17.3 and 19.1). UDP adds only port numbers and a checksum to IP, with no acknowledgments, retransmission, or handshake (Dordal, 2023, Section 16.1). UDP starts faster but leaves reliability to the application.

On campus, the choice depends on whether an application tolerates loss or delay:

- **Administrative systems, the learning platform, and file sharing** need TCP. A grade record with a missing byte is useless, so correctness beats speed.
- **Live virtual lectures and voice calls** suit UDP. They tolerate small losses but not delay, since late packets miss playback. TCP would also hold back all later data until a lost packet was resent, a problem called head-of-line blocking (Dordal, 2023, Section 16.1).
- **DNS lookups** use UDP because one request and reply do not justify a connection (Dordal, 2023, Section 16.1).

## TCP Congestion Management During Peak Hours

When packets overload a link, queues and delay grow, and dropped packets waste the capacity already used to carry them (JimKurose, 2022). TCP reacts through its congestion window, cwnd: slow start doubles it every round trip up to a threshold, after which TCP adds one segment per round trip and halves cwnd when a loss occurs, the additive increase, multiplicative decrease (AIMD) pattern (Dordal, 2023, Sections 19.1 and 19.2). Fast retransmit resends a lost segment after three duplicate ACKs, which cuts recovery from a full timeout to about one round trip (Dordal, 2023, Section 19.3).

During class hours, these mechanisms trade speed for reliability:

- **Reliability** holds, because every lost segment is resent, so exams and registration records arrive complete.
- **Latency** rises, because TCP Reno pushes its window past the optimum and keeps the bottleneck queue partly full (Dordal, 2023, Section 19.1). Every flow sharing that link, including UDP lecture streams, waits in the same queue.
- **Performance** is shared, because AIMD's increase of 1 and decrease of 1/2 help competing connections move toward fair shares (Dordal, 2023, Section 19.10). Short administrative transactions suffer most, since short connections spend their life in slow start and never reach a steady window (Dordal, 2023, Section 19.9).

Mobility adds a problem: TCP treats every loss as congestion, so ordinary Wi-Fi losses on student phones and laptops shrink cwnd needlessly (Dordal, 2023, Section 19.9). UDP has no built-in congestion control, so heavy lecture video could crowd out TCP users, which is why RFC 8085 says UDP applications should control their own sending rate (Eggert et al., 2017). In my cloud work, rising TCP retransmissions are usually the first sign of a saturated link. On campus, I would prioritize live-lecture traffic with QoS and reuse persistent connections for administrative systems.

**Question:** If live-lecture UDP traffic gets strict priority during class hours, how should the network keep TCP-based administrative systems from being starved?

## References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Eggert, L., Fairhurst, G., & Shepherd, G. (2017). *UDP usage guidelines* (RFC 8085). RFC Editor. https://www.rfc-editor.org/rfc/rfc8085

JimKurose. (2022, January 15). *3.6 Principles of congestion control* [Video]. YouTube. https://www.youtube.com/watch?v=Fm92xvIp6JY
