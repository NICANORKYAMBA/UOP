# Data Link Protocols and Collision Strategies

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 2, 2026

## When CSMA/CD and CSMA/CA Fit Best

Both methods listen before sending (carrier sense), but they deal with collisions differently. CSMA/CD (collision detection) lets a station transmit, keep listening, and stop as soon as it hears a collision, then wait a random exponential backoff before trying again (Dordal, 2023, Section 2.1). This works on **shared wired Ethernet**, such as an old coaxial bus or a hub, because a cable lets a sender hear its own signal and any collision on it. Today its role is small: on switched, full-duplex Ethernet every device has its own link to the switch, so collisions cannot occur (Dordal, 2023, Section 2.2).

CSMA/CA (collision avoidance) suits **wireless LANs**. A radio cannot listen while it transmits, and two laptops on opposite sides of a lecture hall may both reach the access point but not hear each other, the hidden node problem (Dordal, 2023, Section 4.1.3). Collisions therefore cannot be detected, so Wi-Fi tries to avoid them: stations wait random backoff times, every frame is confirmed by a link-layer ACK, and the RTS/CTS handshake reserves the channel before large frames (Dordal, 2023, Section 4.2.1; PowerCert Animated Videos, 2019). In a busy classroom with 60 laptops, RTS/CTS costs a little time but prevents repeated collisions at the access point.

## Ethernet, HDLC, and PPP in Different Environments

**Ethernet** is the standard for wired LANs. Its frames carry source and destination MAC addresses and a CRC, with a payload between 46 and 1500 bytes (Neso Academy, 2020a). It adapts to load mainly through switching: as traffic grows, a network moves from shared hubs to switches and from 100 Mbps to gigabit links, and full duplex removes collisions altogether. On Wi-Fi, the same Ethernet addressing is kept, but the access method changes to CSMA/CA.

**HDLC** is a bit-oriented protocol for point-to-point and multipoint WAN links. It frames data between 01111110 flags with bit stuffing and adds sequence numbers and acknowledgments, so it can perform its own error and flow control on long or noisy links (Neso Academy, 2020b). Because there is no contention on a dedicated link, it does not need CSMA at all.

**PPP** is a byte-oriented protocol based on HDLC framing and is used for dial-up, DSL, and, as PPPoE, broadband connections over Ethernet (Dordal, 2023, Section 6.1.5.1). It adds authentication and negotiation of link options, which suits connecting a customer to an ISP. Under heavy load, PPP and HDLC simply fill the link, while Ethernet and Wi-Fi must share the medium, so their efficiency falls as more stations compete.

**Question for the class:** With Wi-Fi 6 and full-duplex switches everywhere, do you think collision handling still matters in modern network design, or has it become mostly a historical topic?

## References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Neso Academy. (2020a, May 1). *Ethernet* [Video]. YouTube. https://www.youtube.com/watch?v=MzhiVE6OuQA

Neso Academy. (2020b, March 18). *High-level data link control (HDLC)* [Video]. YouTube. https://www.youtube.com/watch?v=N2tgsPUPEBE

PowerCert Animated Videos. (2019, January 13). *CSMA/CD and CSMA/CA explained* [Video]. YouTube. https://www.youtube.com/watch?v=iKn0GzF5-IU
