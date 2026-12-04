# Managing Congestion and Routing on a University Campus

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 9, 2026

## Evaluating Congestion Control Methods

Congestion control methods are either open-loop, which prevent congestion before it starts, or closed-loop, which react once it appears. On a campus, open-loop tools fit traffic we can predict. A token bucket gives each class an average rate plus a burst allowance (Dordal, 2023, Section 24.1), so a building link can cap backup or file-sharing traffic while still letting a quick download burst through. Packets marked with DiffServ Expedited Forwarding get priority for VoIP and lecture video, which need low delay more than high bandwidth (Dordal, 2023, Section 25.7.1). The limit of open-loop control is that its settings are fixed, so a surprise event, such as a large live-streamed seminar, can still exceed them.

Closed-loop control covers those surprises. TCP's additive increase, multiplicative decrease (AIMD) cuts the window in half when it detects a loss, then grows it again by one segment per round trip (Dordal, 2023, Section 19.1). This adjusts to class-hour peaks automatically, but only after losses have already slowed users down. A campus therefore needs both: open-loop shaping for known demand and closed-loop feedback for everything else.

## Routing and Transport in Congestion Management

Link-state routing (OSPF) gives every router a full map of the network, so link costs can steer traffic away from slow links, and Equal-Cost Multipath can split load across two links between buildings (Dordal, 2023, Sections 13.5 and 13.7). Distance-vector routing converges slowly after a failure, and while it does, packets can loop and use up bandwidth (Dordal, 2023, Section 13.2). BGP works at the campus edge, choosing which of two upstream providers carries each flow (Dordal, 2023, Section 15.7).

Routing does not react to load in real time, though, so the transport layer has to protect the network. TCP reduces its rate when packets are lost, but UDP has no congestion control. That is why real-time UDP traffic, such as video calls, needs QoS marking and policing at the routers to stop it from starving TCP flows.

## Optimizing the Routing Protocols for Campus Conditions

- **Distance vector:** Use split horizon with poison reverse and triggered updates to shorten loops (Dordal, 2023, Section 13.2.1). RIP's limit of 15 hops makes it fit only small networks, such as a single building.
- **Link state:** Put each building in its own OSPF area so a link failure in Engineering does not cause recalculation everywhere. Set costs by bandwidth and summarize each building's subnets at the area border. This keeps tables small as devices multiply.
- **BGP:** Use LOCAL_PREF to choose the main outbound provider (Dordal, 2023, Section 15.6.2), filter routes on import and export (Dordal, 2023, Section 15.4), and use RPKI to reject hijacked prefixes (Dordal, 2023, Section 15.12.2).

## Question for Discussion

Should a campus combine OSPF cost tuning with QoS marking for video and VoIP, or would adding more bandwidth during peak hours be simpler and cheaper?

## References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html
