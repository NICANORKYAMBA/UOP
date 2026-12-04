# Managing Congestion and Routing on a University Campus

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 9, 2026

## Evaluating Congestion Control Methods

Congestion control methods are either open-loop, which prevent congestion before it starts, or closed-loop, which react once it appears (Engineering Wing, 2022). On a campus, open-loop tools fit traffic we can predict. A token bucket gives each class an average rate plus a burst allowance (Dordal, 2023, Section 24.1), so a building link can cap backup or file-sharing traffic while still letting a quick download burst through. Packets marked with DiffServ Expedited Forwarding get priority for VoIP and lecture video, which need low delay more than high bandwidth (Dordal, 2023, Section 25.7.1). The limit of open-loop control is that its settings are fixed, so a surprise event, such as a large live-streamed seminar, can still exceed them.

TCP's additive increase, multiplicative decrease (AIMD) cuts the window in half when it detects a loss, then grows it again by one segment per round trip (Dordal, 2023, Section 19.1). This adjusts to class-hour peaks automatically, but only after losses have already slowed users down. A campus needs both: shaping for known demand and feedback for surprises.

## Routing and Transport in Congestion Management

Routing chooses the paths, and TCP adjusts its sending rate to whatever those paths can carry, so the two work as a pair. Link-state routing (OSPF) gives every router a full map, so link costs can steer traffic away from busy links, and Equal-Cost Multipath (ECMP) can share load across two links between buildings (Dordal, 2023, Sections 13.5 and 13.7). ECMP keeps each TCP connection on one link, because TCP reads out-of-order packets as loss and would cut its window for no reason (Dordal, 2023, Section 13.7). Distance-vector routing converges slowly after a failure, and looping packets waste bandwidth and cause losses that make every TCP flow slow down (Dordal, 2023, Section 13.2). BGP picks which of two upstream providers carries traffic at the campus edge (Dordal, 2023, Section 15.7).

UDP has no congestion control, so a heavy video stream does not back off while TCP users do. Routers must therefore police and prioritize UDP traffic with QoS.

## Optimizing the Routing Protocols for Campus Conditions

- **Distance vector:** Split horizon, poison reverse, and triggered updates shorten loops (Dordal, 2023, Section 13.2.1), but RIP's 15-hop limit suits only a small topology, such as one building.
- **Link state:** For scalability, give each building its own OSPF area and summarize its subnets, so a failure in Engineering does not trigger recalculation everywhere. Bandwidth-based costs match traffic patterns by sending bulk transfers over the fastest links.
- **BGP:** Use LOCAL_PREF to pick the main provider (Dordal, 2023, Section 15.6.2), filter routes (Dordal, 2023, Section 15.4), and validate them with RPKI (Dordal, 2023, Section 15.12.2), which protects application requirements such as stable video calls from hijacked routes.

## Question for Discussion

Should a campus combine OSPF cost tuning with QoS marking for video and VoIP, or would adding more bandwidth during peak hours be simpler and cheaper?

## References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Engineering Wing. (2022, May 11). *Lec05- Network layer performance (Part-3); Open loop and closed loop congestion control | CN* [Video]. YouTube. https://www.youtube.com/watch?v=KCTQmtWg82Q
