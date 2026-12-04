# CS 2204 Self-Quiz Unit 4: Answers and Reasons

| Q | Answer | Why |
|---|---|---|
| 1 | Receiving positive acknowledgments (ACKs) | Each ACK grows cwnd (slow start, then additive increase); timeouts and drops shrink it |
| 2 | Discover network paths and update routing tables automatically | Dynamic protocols still need some configuration, so "require no configuration" is wrong |
| 3 | It requires updates to network hardware and software to be fully functional | The other options are advantages, or untrue |
| 4 | BGP | Hop count is really RIP (distance vector), which is not listed. Of the options, BGP picks paths by the shortest AS path, which is a hop count of autonomous systems. OSPF and link state use link costs |
| 5 | Token bucket allows bursts of traffic; leaky bucket sends at a constant rate | The token bucket saves tokens while idle, so it can send a burst; the leaky bucket drains at a fixed rate. Pick the option that says this |
