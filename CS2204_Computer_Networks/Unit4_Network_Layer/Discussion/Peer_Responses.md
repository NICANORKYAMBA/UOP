# CS 2204 Unit 4: Peer Responses

Author: Nicanor Maswili
Course: CS 2204 Communications and Networking

Post at least **2** replies by Wednesday, December 9 (minimum 75 words, three to four sentences or more). Three drafts are provided; pick any two.

---

## Peer Response 1: to Bertin Balouki Simyeli

Hi Bertin,

I liked how you tied each protocol to a specific place in the campus, with distance vector only on simple edge links, OSPF between buildings, and BGP at the border. To answer your question, I would give real-time UDP traffic priority but put a ceiling on it. With DiffServ Expedited Forwarding, each router is set with a committed rate for EF traffic, so voice and video calls get low delay up to that rate, and anything above it can be policed (Dordal, 2023, Section 25.7.1). The remaining bandwidth is then shared through fair queuing, so TCP flows still get a fair share. Your point about roaming users matters here: the DSCP marking travels in the packet, so when OSPF moves a user's traffic to another building's router, the same policy must already be configured there, or the call loses its priority mid-session. Would you trust the DSCP markings that student laptops set themselves, or re-mark all traffic at the access switch?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

---

## Peer Response 2: to Bernard Pratt

Hi Bernard,

Your real-world example of reserving 20% of the WAN for video conferencing made the QoS discussion concrete. On your question, I think administrators need both, because they solve different problems. QUIC runs over UDP but brings its own congestion control, including a UDP version of TCP CUBIC (Dordal, 2023, Section 16.1.1), so QUIC traffic already backs off like TCP and is not the "greedy UDP" problem. Congestion control gives fairness, though, not low delay, so a video call using QUIC can still wait in a queue behind large downloads. Router QoS is still the tool that gives real-time traffic short queues. One catch is that QUIC encrypts most of its headers, so routers cannot inspect it closely and must classify it by DSCP marking or by server address instead. In your 20% setup, was that a strict reservation, or could file syncing borrow the unused share when no lectures were running?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

---

## Peer Response 3: to Abubakar Maryam

Hi Abubakar,

Your point that routing protocols do not control congestion directly, but shape where traffic flows and how fast service recovers, is a careful distinction that many posts skip. To answer your question, I would rank applications by how badly delay hurts them and how central they are to the university's mission. Voice and emergency systems come first, then the live event or lecture stream, then interactive web and email, and finally bulk downloads and software updates. DiffServ Assured Forwarding fits this well: it allows up to four classes, and traffic beyond a class's agreed rate is marked with a higher drop precedence instead of being dropped right away (Dordal, 2023, Section 25.7.2). I also think the ranking should be a written policy approved by the university before the event, not a decision made on the night by whoever is on duty. Would you place student entertainment streaming in a lowest "scavenger" class during major events, and how would you explain that choice to students?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html
