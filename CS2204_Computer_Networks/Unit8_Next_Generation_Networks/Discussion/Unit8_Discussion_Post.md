Subject: SDN, NFV, IoT, CDNs and Cellular Networks: One Ecosystem for the Smart City and the Smart Office

## How the five technologies work together in a smart city

Picture a smart city as a body. IoT networks are the senses: traffic cameras, water meters, air quality sensors and connected buses. Cellular networks are the nerves that carry that data. 5G is built to handle "very high traffic densities of devices," and its network slicing lets one physical network run several logical core networks, so a public safety slice can be kept apart from a consumer slice (3GPP, 2023).

SDN is the brain. It separates the control plane from the forwarding plane, so a logically centralized controller can program the whole network through open interfaces (Haleplidis et al., 2015). One policy can then give an ambulance's live video priority over a parking sensor. NFV supplies the muscle. Firewalls, routers and gateways run as software on standard servers instead of dedicated hardware (Chiosi et al., 2012; Zhang, 2018), so extra security capacity can be added for a large event and removed afterwards. CDNs bring citizen services closer by placing cached copies of transport apps, maps and video on servers in many locations (Robinson, 2017), which lowers delivery cost and improves the user experience (Niven-Jenkins et al., 2012).

The pieces reinforce each other: the ETSI white paper calls NFV "highly complementary" to SDN "but not dependent on it," and notes that NFV can provide the infrastructure on which SDN software runs (Chiosi et al., 2012). Together they deliver the efficiency, scalability and connectivity next-generation networks seek (Sil & Chatterjee, 2023).

## Distinct roles in a modern office

In an office with IoT devices, video conferencing and cloud tools, each technology answers a different question:

- **SDN (how traffic flows):** It applies quality of service policies so video calls get priority over large backups, and it isolates IoT devices such as badge readers and cameras from staff laptops. This improves communication and security.
- **NFV (where network functions run):** The firewall, VPN and router can run as virtual functions on one server, as in virtual customer premises equipment (Zhang, 2018). A new branch can be brought online in hours, which helps productivity.
- **CDNs (where content sits):** Cloud tools load faster because static files and updates come from a nearby edge server, saving WAN bandwidth and load on central storage.
- **IoT networks (what data is collected):** Occupancy sensors and smart lighting record room use, and that cloud-stored data guides energy use and booking.
- **Cellular networks (how people and devices connect):** They support mobile staff and give a backup link if the fiber fails.

In short, SDN steers traffic, NFV turns hardware into software, CDNs move content closer, IoT produces data and cellular provides access.

## Question for discussion

RFC 7426 notes that when an SDN switch cannot reach its controller, "the flow will be unavailable until the connection is restored" (Haleplidis et al., 2015). In a smart city, how would you design the control plane so that the controller does not become a single point of failure, and could NFV help?

## References

3GPP. (2023, January 10). *5G system overview*. https://www.3gpp.org/technologies/5g-system-overview

Chiosi, M., Clarke, D., Willis, P., Reid, A., Feger, J., Bugenhagen, M., Khan, W., Fargano, M., Cui, C., Deng, H., Benitez, J., Michel, U., Damker, H., Ogaki, K., Matsuzaki, T., Fukui, M., Shimano, K., Delisle, D., Loudier, Q., . . . Sen, P. (2012, October). *Network functions virtualisation: An introduction, benefits, enablers, challenges & call for action* [White paper]. ETSI. https://portal.etsi.org/NFV/NFV_White_Paper.pdf

Haleplidis, E. (Ed.), Pentikousis, K. (Ed.), Denazis, S., Hadi Salim, J., Meyer, D., & Koufopavlou, O. (2015). *Software-defined networking (SDN): Layers and architecture terminology* (RFC 7426). RFC Editor. https://www.rfc-editor.org/rfc/rfc7426

Niven-Jenkins, B., Le Faucheur, F., & Bitar, N. (2012). *Content distribution network interconnection (CDNI) problem statement* (RFC 6707). RFC Editor. https://www.rfc-editor.org/rfc/rfc6707

Robinson, D. (2017). *Content delivery networks: Fundamentals, design, and evolution*. John Wiley & Sons. https://doi.org/10.1002/9781119249924

Sil, R., & Chatterjee, R. (2023). Evolution of next-generation communication technology. In B. Bhushan, S. K. Sharma, R. Kumar, & I. Priyadarshini (Eds.), *5G and beyond* (pp. 1-17). Springer. https://doi.org/10.1007/978-981-99-3668-7_1

Zhang, Y. (2018). Network function virtualization. In *Network function virtualization: Concepts and applicability in 5G networks* (pp. 37-65). John Wiley & Sons. https://doi.org/10.1002/9781119390633.ch3
