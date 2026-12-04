# Troubleshooting IPv4 and IPv6 Addressing at a New Remote Office

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 9, 2026

This paper explains how I would find and fix the addressing faults cutting the remote office off from the main network.

## The Intended Address Plan

A fault is any gap between a device's settings and the design, so troubleshooting starts with a plan. The company uses the private block 10.0.0.0/8 for IPv4 (Rekhter et al., 1996) and gives each site its own /16, so one summary route covers a whole site. For IPv6, each site gets a /48, which RFC 6177 still treats as a reasonable end-site size, and every VLAN gets a /64 (Narten et al., 2011). The examples use the 2001:db8::/32 documentation prefix.

**Table 1**

*Intended Addressing Plan*

| Network | IPv4 subnet | Gateway | IPv6 prefix |
|---|---|---|---|
| Main office (summary) | 10.10.0.0/16 | | 2001:db8:a::/48 |
| Main office servers | 10.10.5.0/24 | 10.10.5.1 | 2001:db8:a:5::/64 |
| Remote office (summary) | 10.20.0.0/16 | | 2001:db8:b::/48 |
| Remote staff VLAN | 10.20.1.0/24 | 10.20.1.1 | 2001:db8:b:1::/64 |
| Remote printers and servers | 10.20.3.0/24 | 10.20.3.1 | 2001:db8:b:3::/64 |
| WAN link | 10.255.0.0/30 | .1 main, .2 remote | 2001:db8:ffff:1::/64 |

Subnets are sized to need, which is variable-length subnet masking: a /24 gives the staff VLAN 254 hosts with room to grow, while the WAN link needs only two addresses, so a /30 avoids waste (Neso Academy, 2022). The IPv6 subnet ID copies the VLAN number, so 10.20.1.0/24 pairs with 2001:db8:b:1::/64, which makes dual-stack records easy to check. In the staff VLAN, .2 to .19 are kept for static devices and DHCP leases .20 to .250.

## Part 1: How I Would Diagnose the Problem

I would work from the bottom of the stack upward, starting with facts: which users fail, whether they fail on IPv4, IPv6, or both, and whether the problem is constant or comes and goes. A fault hitting everyone points to the router or WAN; one hitting a few machines points to their settings.

On an affected laptop I would then run `ipconfig /all` (Windows) or `ip addr` and `ip route` (Linux) and test outward in steps: ping the gateway, ping the remote router's WAN address 10.255.0.2, ping the main router at 10.255.0.1, and finally ping a main office server such as 10.10.5.20. I would repeat the same steps for IPv6 with `ping -6`. The first step that fails shows where the fault is. If pings by address work but names fail, the problem is DNS, which `nslookup` confirms, and not addressing at all (Dordal, 2023, Section 10.1.2). Where pings stop partway, `traceroute` (`tracert` on Windows) shows the last router that answered, because each router returns an ICMP Time Exceeded message (Dordal, 2023, Section 10.4.1).

## Part 2: Finding and Resolving Each Fault

### Fault 1: A subnet mask mismatch on hosts

One laptop had been set by hand to 10.20.1.57 with mask 255.0.0.0, the old Class A default, instead of 255.255.255.0 (Neso Academy, 2022). A host decides whether a destination is local by ANDing both addresses with its own mask and comparing the results (Dordal, 2023, Section 9.5):

- With the wrong /8 mask: 10.20.1.57 AND 255.0.0.0 = 10.0.0.0, and 10.10.5.20 AND 255.0.0.0 = 10.0.0.0. The results match, so the laptop treats the main office server as a neighbor and sends an ARP request for it on the local LAN. Nobody answers, so the traffic never reaches the gateway.
- With the correct /24 mask: the results are 10.20.1.0 and 10.10.5.0. They differ, so the packet goes to the gateway, 10.20.1.1, as it should.

So Internet sites still worked while every main office resource failed, and `ip neigh` showed an "incomplete" entry for 10.10.5.20. A mask that is too long breaks things the other way. A laptop set to 10.20.1.200/25 sees its gateway 10.20.1.1 as outside its own subnet, so it cannot use that gateway at all. The fix is to remove static settings and let DHCP supply the mask, because every host must know the correct mask for each of its interfaces (Dordal, 2023, Section 9.6). I would also check the router side with `show ip interface brief` and `show running-config interface`. A /29 typed on one end of the /30 WAN link would stop an OSPF neighbor from forming over an Ethernet hand-off, because OSPF compares masks in its Hello packets (Moy, 1998).

### Fault 2: An overlapping subnet between sites

The remote printer and server VLAN had been built from a copied template as 10.10.200.0/24, which lies inside the main office's 10.10.0.0/16 and was already used there for Wi-Fi. Running `show ip route` on the main router showed 10.10.200.0/24 as a directly connected network. Replies to the remote printers stayed on the main office Wi-Fi, and a traceroute from the main office stopped at the first hop. I would renumber the VLAN to 10.20.3.0/24, inside the remote site's own block, then update the router interface, DHCP scope, and printer settings. Keeping each site inside its own /16 means the main router needs only the single summary route 10.20.0.0/16 (Dordal, 2023, Section 9.6.1).

### Fault 3: A duplicate IPv4 address

A printer was set statically to 10.20.1.50, an address that was also inside the DHCP pool. When DHCP leased .50 to a laptop, both devices answered ARP requests, and connections dropped at random. Running `arp -a` several times showed the MAC address for .50 changing between two values. `arping -D 10.20.1.50` confirmed that a second device was replying, using the probe method from RFC 5227 (Cheshire, 2008; Dordal, 2023, Section 10.2.1). `show mac address-table address <MAC>` on the switch then gave the port each device was on. The fix was to move the printer to 10.20.1.10, outside the pool, or give it a DHCP reservation, then renew the laptop's lease with `ipconfig /release` and `/renew`. The DHCP server's conflict check, which pings an address before leasing it, prevents repeats.

### Fault 4: IPv6 prefix and router advertisement problems

Several hosts had only an fe80:: link-local address and no global one. `ip -6 addr` and `ip -6 route` showed no default route, and two things were wrong:

1. The remote router's LAN interface had been given 2001:db8:b::1/48 instead of a /64. SLAAC builds an address by joining a /64 prefix to a 64-bit interface identifier, so hosts ignored the advertised prefix (Thomson et al., 2007; Dordal, 2023, Sections 11.3 and 11.7.2). Setting the interface to 2001:db8:b:1::1/64 fixed it.
2. A new firewall rule blocked all ICMPv6. IPv6 depends on ICMPv6 for Router Advertisements, which give hosts their default router and prefix, and for Neighbor Solicitations, which replace ARP (Dordal, 2023, Sections 11.6.1 and 11.6.2). `rdisc6 eth0` received no reply, and Wireshark showed Router Solicitations going unanswered (filter `icmpv6.type == 133 || icmpv6.type == 134`). Allowing ICMPv6 Neighbor Discovery types 133 to 137 brought the routes back.

A third IPv6 fault was a duplicate address. Two servers had been set by hand to 2001:db8:b:3::10. Duplicate Address Detection sends a Neighbor Solicitation for the address before using it, so the second server marked its copy as "dadfailed" and did not use it (Dordal, 2023, Section 11.7.1). `ip -6 addr` showed that flag; the fix was a new address for the second server, recorded in the plan.

### Fixing faults without disrupting work

To avoid disrupting work, I would change one device or VLAN at a time in a planned window, with a written rollback step. Before any renumbering, I would shorten DHCP lease times so that clients pick up new settings quickly. After each change I would repeat the same ping and traceroute tests on both IPv4 and IPv6, then update the IP address management (IPAM) record or spreadsheet so that it matches the network again.

## Part 3: Summary of the Troubleshooting Approach

My approach compared every device with a written plan and tested from the host outward, one layer at a time. Address math explained each symptom, and each fix was rechecked with the tests that found it. Table 2 lists the main tools and what each one revealed.

**Table 2**

*Diagnostic Tools and Their Uses*

| Tool or technique | What it showed |
|---|---|
| `ipconfig /all`, `ip addr`, `ip -6 addr` | Wrong masks, missing global IPv6 addresses, DAD failures |
| `ping` and `ping -6`, step by step | The first hop where traffic stopped |
| `traceroute` or `tracert` | The last router that answered, as on the overlapping VLAN |
| `arp -a`, `ip neigh`, `arping -D` | Incomplete ARP entries and duplicate IPv4 addresses |
| `show ip interface brief`, `show ip route`, `show ip ospf neighbor` | Router masks, conflicting routes, and failed WAN neighbors |
| `show mac address-table` | The switch port of each conflicting device |
| `rdisc6` and Wireshark | Missing Router Advertisements and blocked ICMPv6 |
| `nslookup` | Ruling DNS in or out |
| Subnet calculator (`ipcalc`) and IPAM | Overlaps checked before an address is assigned |

To prevent repeats, every site keeps its own summarized block, DHCP supplies masks and gateways, static devices sit outside the pool, LANs use /64 prefixes, and firewalls allow Neighbor Discovery.

## References

Cheshire, S. (2008). *IPv4 address conflict detection* (RFC 5227). RFC Editor. https://www.rfc-editor.org/rfc/rfc5227

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Moy, J. (1998). *OSPF version 2* (RFC 2328). RFC Editor. https://www.rfc-editor.org/rfc/rfc2328

Narten, T., Huston, G., & Roberts, L. (2011). *IPv6 address assignment to end sites* (RFC 6177). RFC Editor. https://www.rfc-editor.org/rfc/rfc6177

Neso Academy. (2022, July 1). *Classless addressing (Part 2)* [Video]. YouTube. https://www.youtube.com/watch?v=PGwtar-BZzs

Rekhter, Y., Moskowitz, B., Karrenberg, D., de Groot, G. J., & Lear, E. (1996). *Address allocation for private internets* (RFC 1918). RFC Editor. https://www.rfc-editor.org/rfc/rfc1918

Thomson, S., Narten, T., & Jinmei, T. (2007). *IPv6 stateless address autoconfiguration* (RFC 4862). RFC Editor. https://www.rfc-editor.org/rfc/rfc4862
