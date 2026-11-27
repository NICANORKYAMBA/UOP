# CS 2204 Unit 3: Peer Responses

Author: Nicanor Maswili
Course: CS 2204 Communications and Networking

Post at least **2** replies by Wednesday, December 2 (minimum 75 words, three to four sentences or more). Each reply connects to the classmate's post, answers or extends it, cites the course textbook with a link, and asks a question. Three drafts are provided; pick any two.

---

## Peer Response 1: to Noel Naing Ye Kyaw

Hi Noel,

You explained clearly why a radio cannot hear a collision while it transmits, and why the hidden station problem pushes Wi-Fi toward avoidance instead of detection. To answer your question, I think CSMA/CD matters most today when troubleshooting a duplex mismatch. If one end of a link is set to full duplex and the other falls back to half duplex, the half-duplex side still runs collision detection and backoff, so it reports late collisions and CRC errors while the link looks "up" and only feels slow. Dordal (2023, Section 2.1.7) notes that Fast Ethernet still supports the original half-duplex mode, so this behaviour has not fully disappeared. Knowing how collisions and the slot time work (Dordal, 2023, Section 2.1.5) is what makes those error counters make sense. Have you seen a case where hard-coding speed and duplex on one side caused this?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). Loyola University Chicago. http://intronetworks.cs.luc.edu/current2/html/ethernet1.html#the-slot-time-and-collisions

---

## Peer Response 2: to Janne Vuorela

Hi Janne,

I liked that you separated HDLC as a name from what Cisco's version actually does, because many people assume retransmission comes with it. On your question, I would check signal quality first. The internet connection is shared by both the wired and wireless users, so if video calls work well over Ethernet, the uplink is probably not the problem. Signal comes before contention because a weak signal causes a chain reaction: Dordal (2023, Section 4.2.2) explains that when link-layer ACKs go missing, Wi-Fi senders drop to lower bit rates, and slower frames hold the channel longer, which then increases contention for everyone else. A quick look at signal strength and the current data rate on the affected laptop usually shows this right away. Would you move the access point closer first, or switch the calls to the 5 GHz band?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). Loyola University Chicago. http://intronetworks.cs.luc.edu/current2/html/wireless.html#dynamic-rate-scaling

---

## Peer Response 3: to Bertin Balouki Simyeli

Hi Bertin,

Your point that PPP leaves recovery to TCP is a good one, and it leads straight to your question. I think Layer 2 recovery stays critical on Wi-Fi under heavy traffic. TCP reads lost packets as congestion and slows down, so if every radio loss reached TCP, a busy wireless network would keep cutting its own speed even when the real cause was noise. Wi-Fi avoids this with link-layer ACKs, which Dordal (2023, Section 4.2.1.1) notes are separate from TCP ACKs, so the sender retries a lost frame within microseconds and TCP never sees the loss. The same reasoning applies to cellular and satellite links, where errors are common and round-trip times are long. Do you think HDLC-style retransmission still makes sense on modern fiber links, where errors are already rare?

References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). Loyola University Chicago. http://intronetworks.cs.luc.edu/current2/html/wireless.html#link-layer-acks
