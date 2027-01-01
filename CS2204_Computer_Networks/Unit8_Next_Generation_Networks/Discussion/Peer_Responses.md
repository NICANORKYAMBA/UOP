# CS 2204 Unit 8: Peer Replies

## Reply to Temitope Akingbade

Hi Temitope, I like how you ended by naming the trade-offs, because centralized control is both SDN's strength and its weak spot. RFC 7426 notes that when a switch loses its controller, "the flow will be unavailable until the connection is restored," and that a list of non-collocated controllers improves tolerance at some cost to consistency (Haleplidis et al., 2015). So the first part of my answer to your question is to never run the city on a single controller. For privacy, I would process sensor data near where it is collected. 3GPP's edge computing places computing power as "physically close" to users as possible (3GPP, 2023), so a gateway could send only counts or alerts rather than raw camera footage. The controller would then see traffic flows but not personal data. Do you think cities should publish which data their sensors keep, so residents can judge the risk for themselves?

References

3GPP. (2023, January 10). *5G system overview*. https://www.3gpp.org/technologies/5g-system-overview

Haleplidis, E. (Ed.), Pentikousis, K. (Ed.), Denazis, S., Hadi Salim, J., Meyer, D., & Koufopavlou, O. (2015). *Software-defined networking (SDN): Layers and architecture terminology* (RFC 7426). RFC Editor. https://www.rfc-editor.org/rfc/rfc7426

## Reply to Janne Vuorela

Hi Janne, your Turku example made the five technologies easy to follow, especially the point that only the stop marker needs updating when the detour changes. To answer your question, I think the app should keep showing the base map, the last confirmed detour stop and the normal timetable, each labeled with the time it was last updated. HTTP already supports this: the stale-if-error extension lets a cache serve a stale response "when an error is encountered" (Nottingham, 2010). The CDN could keep serving the last detour map even if the live feed goes down. The risk is that a stale stop sends people to the wrong corner, so the label matters as much as the data. I would also show a short message that live tracking is unavailable. How long do you think a detour marker should stay on screen without fresh confirmation before the app hides it?

References

Nottingham, M. (2010). *HTTP Cache-Control extensions for stale content* (RFC 5861). RFC Editor. https://www.rfc-editor.org/rfc/rfc5861

## Reply to Faruq Raji

Hi Faruq, your office section is well organized, and linking uRLLC to emergency vehicles shows why slicing matters. 3GPP describes each slice as a separate core network "specialised in the provisioning of a given set of services" (3GPP, 2023), yet all slices still share the same hardware and orchestration layer. I think that shared layer is where cross-slice movement is most likely. The ETSI white paper lists "ensuring security from attack and misconfiguration" as a key NFV challenge (Chiosi et al., 2012), so one wrong rule in the orchestrator could join two slices that should stay apart. A virtual firewall placed where the slices meet, with a default-deny policy, would help. However, the firewall is also software on the same platform, so its configuration needs the same review as the slices. Would you also tie those rules to the SDN controller, so a misconfigured firewall can be detected and corrected automatically?

References

3GPP. (2023, January 10). *5G system overview*. https://www.3gpp.org/technologies/5g-system-overview

Chiosi, M., Clarke, D., Willis, P., Reid, A., Feger, J., Bugenhagen, M., Khan, W., Fargano, M., Cui, C., Deng, H., Benitez, J., Michel, U., Damker, H., Ogaki, K., Matsuzaki, T., Fukui, M., Shimano, K., Delisle, D., Loudier, Q., . . . Sen, P. (2012, October). *Network functions virtualisation: An introduction, benefits, enablers, challenges & call for action* [White paper]. ETSI. https://portal.etsi.org/NFV/NFV_White_Paper.pdf
