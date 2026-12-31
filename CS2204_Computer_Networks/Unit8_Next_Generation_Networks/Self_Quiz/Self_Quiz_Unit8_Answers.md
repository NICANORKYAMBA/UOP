# CS2204 Unit 8 Self-Quiz Answers

1. IoT networks operate independently and do not rely on centralized control: **FALSE**. IoT traffic rides on cellular and other networks and is often managed by SDN controllers and cloud platforms.
2. NFV and SDN serve similar purposes: **FALSE**. They are complementary but different. SDN separates the control plane from the data plane; NFV runs network functions as software on standard servers. ETSI calls NFV "highly complementary to SDN, but not dependent on it" (Chiosi et al., 2012). (If the key marks this TRUE, it is treating both as "making networks flexible"; flag it and tell me.)
3. Deploying network functions as software instances: **Network Functions Virtualization (NFV)**.
4. How SDN prioritizes IoT traffic: **By enforcing quality of service (QoS) based on predefined policies**.
5. Drawback of relying heavily on SDN: **Single point of failure** (RFC 7426: if a switch cannot reach its controller, "the flow will be unavailable until the connection is restored").
