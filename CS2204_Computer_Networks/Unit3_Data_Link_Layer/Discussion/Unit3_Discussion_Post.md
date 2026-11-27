# Data Link Protocols and Collision Strategies

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 2, 2026

## When CSMA/CD and CSMA/CA Fit Best

Both methods listen before sending (carrier sense), but they deal with collisions differently. CSMA/CD (collision detection) lets a station transmit, keep listening, and stop as soon as it hears a collision, then wait a random exponential backoff before trying again (Dordal, 2023, Section 2.1). This works on **shared wired Ethernet**, such as an old coaxial bus or a hub, because a cable lets a sender hear its own signal and any collision on it. Today its role is small: on switched, full-duplex Ethernet every device has its own link to the switch, so collisions cannot occur (Dordal, 2023, Section 2.2).

CSMA/CA (collision avoidance) suits **wireless LANs**. A radio cannot listen while transmitting, and two laptops at opposite ends of a hall may reach the access point without hearing each other, the hidden node problem (Dordal, 2023, Section 4.1.3). Collisions therefore cannot be detected, so Wi-Fi tries to avoid them: stations wait random backoff times, every frame is confirmed by a link-layer ACK, and the RTS/CTS handshake reserves the channel before large frames (Dordal, 2023, Section 4.2.1; PowerCert Animated Videos, 2019). In a busy classroom with 60 laptops, RTS/CTS costs a little time but prevents repeated collisions at the access point.

## Ethernet, HDLC, and PPP in Different Environments

**Ethernet** is the standard for wired LANs, carrying MAC addresses, a CRC, and 46 to 1500 bytes of payload (Neso Academy, 2020a). On a shared segment, heavy load means more collisions and longer exponential backoff, so throughput falls (Dordal, 2023, Section 2.1). Switches and full duplex remove that limit, and faster links absorb growth. On Wi-Fi the addressing stays the same, but access changes to CSMA/CA, and stations drop to slower data rates when the signal weakens.

**HDLC** suits dedicated WAN links. It frames data between 01111110 flags with bit stuffing and uses sequence numbers and acknowledgments, so on a noisy link it retransmits damaged frames, and its sliding window keeps the line busy under steady load (Neso Academy, 2020b). With no contention, it needs no CSMA.

**PPP** uses HDLC-style framing for dial-up, DSL, and PPPoE broadband (Dordal, 2023, Section 6.1.5.1). Its Link Control Protocol negotiates options such as the maximum receive unit and can switch on link-quality monitoring, so a degrading line is noticed before users complain (Simpson, 1994).

As load rises, point-to-point HDLC and PPP simply fill their dedicated link, while Ethernet hubs and Wi-Fi lose efficiency because more stations compete for one medium.

**Question for the class:** With Wi-Fi 6 and full-duplex switches everywhere, do you think collision handling still matters in modern network design, or has it become mostly a historical topic?

## References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Neso Academy. (2020a, May 1). *Ethernet* [Video]. YouTube. https://www.youtube.com/watch?v=MzhiVE6OuQA

Neso Academy. (2020b, March 18). *High-level data link control (HDLC)* [Video]. YouTube. https://www.youtube.com/watch?v=N2tgsPUPEBE

PowerCert Animated Videos. (2019, January 13). *CSMA/CD and CSMA/CA explained* [Video]. YouTube. https://www.youtube.com/watch?v=iKn0GzF5-IU

Simpson, W. (Ed.). (1994). *The point-to-point protocol (PPP)* (RFC 1661). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc1661
