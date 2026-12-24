# CS 2204 Self-Quiz Unit 7 Answers

1. **Limited to detecting known attacks only.** A signature IDS matches traffic against patterns of attacks that are already known, so new (zero-day) attacks with no signature are missed. Needing constant signature updates is a consequence of this limit, which is why "known attacks only" is the main drawback.
2. **By minimizing the complexity of queries.** Simpler, indexed queries do less work and need fewer round trips.
3. **80.** HTTPS uses 443, FTP uses 21, and 8080 is only a common alternate port.
4. **Secondary Server.** It holds a copy of the zone, received by zone transfer from the primary, and answers if the primary fails.
5. **Anomaly-based IDS.** It learns a baseline of normal behavior and flags deviations from it.
