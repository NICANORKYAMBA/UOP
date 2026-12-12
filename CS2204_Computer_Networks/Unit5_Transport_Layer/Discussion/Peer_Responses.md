# CS 2204 Unit 5: Peer Responses

Author: Nicanor Maswili
Course: CS 2204 Communications and Networking

Post at least **2** replies by Wednesday, December 16 (minimum 75 words, three to four sentences or more). Three drafts are provided; pick any two.

---

## Peer Response 1: to Zain Ul Abideen

Hi Zain,

Your live-lecture example, where the next video frame matters more than an old lost packet, explains UDP's value very clearly. To answer your question, the main problem is the shared queue. Dordal notes that TCP Reno keeps the bottleneck queue partly full, so lecture packets end up waiting behind bulk TCP downloads even when no UDP packet is lost (Dordal, 2023, Section 19.1). Marking lecture traffic for DiffServ Expedited Forwarding gives it low queuing delay up to a committed rate at each router (Dordal, 2023, Section 25.7.1), so the fix is a separate queue, not more bandwidth. One small note: your "TCP congestion control" reference links to tcpB.html, which is Chapter 18 on TCP issues, while slow start and Reno are in reno.html (Chapter 19). Would you cap the lecture class so a large event cannot starve exam uploads?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

---

## Peer Response 2: to Abba Abubakar

Hi Abba,

I agree with your balanced design, and your point that TCP's retransmissions protect submissions even when downloads slow down is important for administrative systems. One idea that helps answer your question is that "UDP" no longer always means uncontrolled traffic. Google's Chrome browser uses QUIC, which runs over UDP but adds its own congestion control and avoids TCP's head-of-line blocking between streams (Dordal, 2023, Section 16.1.1). RFC 8085 also says applications that use UDP should control their sending rate (Eggert et al., 2017), so the administrator can allow low-latency lecture tools as long as they back off like TCP does. Mobility matters too: TCP treats every loss as congestion, so ordinary Wi-Fi losses slow students' laptops for no real reason (Dordal, 2023, Section 19.9). Would you put lecture traffic on a separate Wi-Fi network during peak hours?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Eggert, L., Fairhurst, G., & Shepherd, G. (2017). *UDP usage guidelines* (RFC 8085). RFC Editor. https://www.rfc-editor.org/rfc/rfc8085

---

## Peer Response 3: to Wisdom Senyonu

Hi Wisdom,

Your warning that UDP does not slow down on its own is exactly right, and RFC 8085 backs it up: an application that does not use a congestion-controlled transport should still control the rate of its UDP traffic (Eggert et al., 2017). I would add one detail on fast recovery, because it explains why Reno handles peak hours better than older TCP. Under Tahoe, a loss detected by duplicate ACKs sends cwnd back to 1 and restarts slow start, while Reno's fast recovery moves straight to half the old window within about one round trip (Dordal, 2023, Sections 19.3 and 19.4). Short tasks like portal logins and registration requests, however, often finish while still in slow start, so they gain little from it (Dordal, 2023, Section 19.9). Do you think keeping persistent connections open to the student portal would help during registration week?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Eggert, L., Fairhurst, G., & Shepherd, G. (2017). *UDP usage guidelines* (RFC 8085). RFC Editor. https://www.rfc-editor.org/rfc/rfc8085
