# GitHub Copilot Design Log

I used GitHub Copilot Chat on github.com (Copilot Free) as a design aid. I checked each answer against the project requirements, the subnet math, and what Cisco Packet Tracer actually supports. I did not accept anything just because Copilot said it.

Tool: GitHub Copilot Chat on github.com (Copilot Free)

## Interaction 1 - Endpoint count

**Date:** 2026-12-04

**Prompt:**

> I am designing a campus network with three two-story buildings. Building A: 12 classrooms (Lab A 20 PCs, Lab B 10 PCs, 10 lecture rooms with 1 PC), 18 offices with 1 workstation and 1 network printer each. Building B: 10 classrooms (Lab C 15 PCs, 9 lecture rooms with 1 PC), 14 offices. Building C: 8 lecture classrooms with 1 PC, 11 offices. Count the wired endpoints per building and suggest how many 24-port access switches each floor needs if every floor has its own switch closet.

**Copilot recommendation summary:**

- Copilot counted 76 wired endpoints in Building A, 38 in Building B, and 19 in Building C.
- It assumed only Building A offices have network printers, because printers were not specified for Buildings B and C.
- It split the endpoints roughly evenly across two floors and recommended two 24-port switches per floor in Building A, and one per floor in Buildings B and C.
- It called these minimum counts based on port capacity, and said a final count should wait on the room-by-room floor layout, especially if both labs in Building A sit on one floor.
- It noted that if Buildings B and C also need office printers, 14 endpoints should be added to B and 11 to C.

**Decision (accepted/modified/rejected):** Modified

**Technical reason:**

The classroom counts match our design (40 in A, 24 in B, 8 in C). Our README treats every office as one workstation plus one network printer, including the 14 offices in B and the 11 offices in C. That gives 76 wired endpoints in A, 52 in B, and 30 in C, which matches the device totals in the README (45 lab PCs, 27 lecture-room PCs, 43 workstations, and 43 printers). With 52 endpoints in Building B, one floor needs more than 24 ports, so we used two access switches on Building B floor 2 (BLDGB-F2-SW1 and BLDGB-F2-SW2). Building C still fits on one 24-port switch per floor. We accepted the method and the Building A switch count, and we changed the B and C endpoint counts and the Building B floor 2 switch count.

## Interaction 2 - VLSM addressing table

**Date:** 2026-12-04

**Prompt:**

> Using 10.50.0.0/16 and VLSM, design subnets for these VLANs with about 50% growth: Computer Science 35 hosts, Engineering 34, Business 25, Mathematics and Science 18, Humanities 16, Arts and Communication 14, Administration 10, IT staff 6, IT Sandbox 2, servers 8, four wireless subnets (120, 100, 70 and 60 users), management subnets, a DMZ for 2 servers and four /30 point-to-point links. Give network, prefix, mask, gateway, usable range and broadcast for each, allocated largest first.

**Copilot recommendation summary:**

- Copilot allocated 10.50.0.0/16 largest first, applied about 50% growth, and used the first usable address as the gateway.
- The four wireless subnets and the department subnets from Computer Science through Administration match our table exactly (same network, prefix, mask, gateway, usable range, and broadcast).
- It sized the server subnet as 10.50.4.64/28 and IT staff as 10.50.4.80/28, then placed six per-floor management /28s starting at 10.50.4.96.
- It placed the IT Sandbox at 10.50.4.192/29, the DMZ at 10.50.4.200/29 (gateway 10.50.4.201), and four /30 links at 10.50.4.208, 10.50.4.212, 10.50.4.216, and 10.50.4.220.
- It assumed 12 management addresses per floor after growth.

**Decision (accepted/modified/rejected):** Modified

**Technical reason:**

We kept the wireless and department blocks that already matched. We sized the server VLAN as 10.50.4.64/27, not /28, because eight servers with 100% growth plus a gateway need 17 addresses, which does not fit in a /28. That shifts IT staff to 10.50.4.96/28 and the IT Sandbox to 10.50.4.112/28. Copilot's management /28s at 10.50.4.96 and 10.50.4.112 would have collided with those two VLANs, and answer 5 later flagged that overlap in its own plan. We used four management subnets, one for the core and one per building (MGMT-CORE 10.50.4.128/28, MGMT-A 10.50.4.144/28, MGMT-B 10.50.4.160/28, MGMT-C 10.50.4.176/29), not six per-floor management VLANs. The DMZ is 10.50.4.184/29 with gateway 10.50.4.185, and the four /30 links start at 10.50.4.192.

## Interaction 3 - OSPF design

**Date:** 2026-12-04

**Prompt:**

> Write an OSPF design and Cisco IOS configuration for a core Catalyst 3650 and three Catalyst 3560 distribution switches connected with routed /30 links, where the core also has a default route to an ASA firewall. Should the ASA 5506-X run OSPF too in Cisco Packet Tracer?

**Copilot recommendation summary:**

- Copilot recommended single-area OSPF (area 0), with the core as the hub, a static default route toward the firewall, and `default-information originate` so the distribution switches learn the default route.
- It said not to run OSPF hellos on the ASA-facing interface, and to keep user VLAN SVIs passive.
- It used OSPF process 10, router IDs 10.255.0.1 through 10.255.0.4, and /30 addresses from its own VLSM plan (core-to-distribution links at 10.50.4.208, 10.50.4.212, and 10.50.4.216, plus a new core-to-ASA link at 10.50.4.224/30).
- It correctly advised static routing on the ASA rather than OSPF, with a route for 10.50.0.0/16 back toward the core.
- It also claimed Packet Tracer 8.x has no ASA 5506-X and only a simulated ASA 5505.

**Decision (accepted/modified/rejected):** Modified

**Technical reason:**

We accepted the OSPF design itself. CORE-SW1 and the three distribution switches run OSPF in area 0, use `passive-interface default` so only the backbone links form neighbors, and CORE-SW1 has a static default route to 10.50.4.194 with `default-information originate`. CAMPUS-FW1 uses static routes only: a default out to EDGE-RTR1 at 203.0.113.1, and `route inside 10.50.0.0 255.255.0.0 10.50.4.193`. We used OSPF process 1 and router IDs 1.1.1.1, 2.2.2.2, 3.3.3.3, and 4.4.4.4, with our own /30 addresses (P2P-FW-CORE 10.50.4.192/30, then 10.50.4.196, 10.50.4.200, and 10.50.4.204). CORE-SW1 Gi1/0/1 faces the ASA and is left passive, so no OSPF adjacency is attempted with the firewall. We rejected the claim that Packet Tracer has no ASA 5506-X. Packet Tracer 8 and 9 include that model, and CAMPUS-FW1 is an ASA 5506-X. The advice not to rely on OSPF on the Packet Tracer ASA is still valid, and we followed it.

## Interaction 4 - ASA firewall, DMZ and NAT

**Date:** 2026-12-04

**Prompt:**

> Give me Cisco ASA 5506-X configuration for Packet Tracer with inside (10.50.4.194/30), outside (203.0.113.2/29) and dmz (10.50.4.185/29) interfaces. Internal 10.50.0.0/16 users need PAT to the Internet, and a DMZ web server 10.50.4.186 must be reachable from the Internet on HTTP as 203.0.113.3. Internal hosts must not be reachable from outside.

**Copilot recommendation summary:**

- Copilot said Packet Tracer does not emulate a real ASA 5506-X and produced a 5505-style config with VLAN interfaces (Vlan1 inside, Vlan2 outside, Vlan3 dmz) and switchport assignments on Ethernet0/0 through 0/2.
- It used classic NAT syntax: `nat (inside) 1` plus `global (outside) 1 interface` for PAT, and `static (dmz,outside) 203.0.113.3 10.50.4.186` for the web server.
- The interface addresses and security levels matched the prompt: inside 10.50.4.194/30 at level 100, outside 203.0.113.2/29 at level 0, and dmz 10.50.4.185/29 at level 50.
- It added a default route to 203.0.113.1, an inside route for 10.50.0.0/16 via 10.50.4.193, and an outside ACL that permits HTTP to the mapped address 203.0.113.3.

**Decision (accepted/modified/rejected):** Modified

**Technical reason:**

We accepted the security levels, the interface IP addresses, PAT for 10.50.0.0/16, static NAT of WEB-DMZ1 to 203.0.113.3, and the two static routes. Those are all in CAMPUS-FW1.txt. We rejected the 5505-style VLAN interfaces and the older `nat`, `global`, and `static` commands. The Packet Tracer ASA 5506-X uses routed GigabitEthernet1/1 (outside), GigabitEthernet1/2 (inside), and GigabitEthernet1/3 (dmz), with object NAT: `nat (inside,outside) dynamic interface` and `nat (dmz,outside) static 203.0.113.3`. Our ACL `OUTSIDE-IN` permits HTTP (and ping) to the real address 10.50.4.186, which is the correct reference for this NAT style, not the mapped address 203.0.113.3 that Copilot used.

## Interaction 5 - ACL for the IT Sandbox

**Date:** 2026-12-04

**Prompt:**

> Write a Cisco extended ACL for a 3560 switch SVI so the IT Sandbox subnet 10.50.4.112/28 cannot reach the Administration network, the server network, or any management network inside 10.50.0.0/16, but can still get a DHCP address from the switch and reach the Internet.

**Copilot recommendation summary:**

- Copilot warned that 10.50.4.112/28 was already used for Management Building A Floor 2 in its VLSM plan, so using it for the Sandbox would overlap unless one of those VLANs was readdressed.
- It still wrote ACL SANDBOX-IN on the assumption that the overlap was fixed and the Sandbox stayed at 10.50.4.112/28.
- The ACL permits DHCP (udp bootpc to bootps), denies the Sandbox to Administration 10.50.4.32/27, Servers 10.50.4.64/28, and six management /28s (including a deny to 10.50.4.112/28 itself), then permits all other Sandbox traffic.
- It noted that a deny to the Sandbox's own subnet does not isolate hosts on the same VLAN, because that traffic does not pass through the SVI, and that Sandbox and management devices must be in separate VLANs for isolation to work.

**Decision (accepted/modified/rejected):** Modified

**Technical reason:**

In our plan, 10.50.4.112/28 is only the IT Sandbox (VLAN 50). Management is on separate subnets, so the overlap Copilot flagged does not exist in our design. We kept the Sandbox at 10.50.4.112/28. We kept the ACL name SANDBOX-IN and applied it inbound on BLDGA-DIST1 VLAN 50. We permit DHCP (`permit udp any any eq 67`) and same-subnet traffic, then use one statement, `deny ip 10.50.4.112 0.0.0.15 10.50.0.0 0.0.255.255`, so the Sandbox cannot reach Administration, the servers, or any management network. A final `permit ip 10.50.4.112 0.0.0.15 any` allows Internet access. We did not use Copilot's per-subnet deny list or the self-deny for 10.50.4.112/28. Copilot's server deny also used 10.50.4.64/28, but our server VLAN is 10.50.4.64/27, so that deny would have been too narrow.

## Interaction 6 - Wireless AP plan

**Date:** 2026-12-04

**Prompt:**

> Plan wireless coverage for three two-story buildings and an outdoor common area using Cisco Packet Tracer AccessPoint-PT devices with one campus-wide SSID. What is the strongest security option Packet Tracer supports, how many APs do I need, and which channels should I use?

**Copilot recommendation summary:**

- Copilot said the strongest security AccessPoint-PT commonly simulates is WPA-PSK (WPA1), and that WPA1 is outdated and not suitable for a real campus.
- It recommended one campus-wide SSID and a strong pre-shared key on every AP, and avoiding Open and WEP.
- It estimated 8 APs: one on each of the six indoor floors, plus two outdoor APs (or one if the common area is compact).
- It used non-overlapping 2.4 GHz channels 1, 6, and 11. The six indoor assignments were A floor 1 = 1, A floor 2 = 6, B floor 1 = 11, B floor 2 = 1, C floor 1 = 6, and C floor 2 = 11.
- It warned that one SSID with four wireless subnets may be hard to do on AccessPoint-PT, and suggested separate SSIDs in the simulation.

**Decision (accepted/modified/rejected):** Modified

**Technical reason:**

We rejected the claim that WPA1 is the strongest option in Packet Tracer. AccessPoint-PT and the WPC300N laptop card support WPA2-PSK with AES, and every AP uses that with SSID `CAMPUS-WIFI`. We used 7 APs, not 8: one on each floor of the three buildings, plus one outdoor AP (AP-OUTDOOR-01) on channel 6. The six indoor channel assignments match Copilot's table. We kept one SSID and still used four wireless VLANs (WLAN-A, WLAN-B, WLAN-C, and WLAN-OUT) by connecting each AP to the correct access-switch VLAN, as set out in end-devices-gui-settings.md.

## Summary of evaluation

| # | Topic | Decision | Main reason |
|---|---|---|---|
| 1 | Endpoint count | Modified | Classroom counts were kept; office printers were also counted in Buildings B and C, which added a second switch on Building B floor 2. |
| 2 | VLSM table | Modified | Wireless and department subnets were kept; servers, IT, management, DMZ, and /30 links were re-laid so they do not overlap. |
| 3 | OSPF | Modified | Area 0, static ASA routes, and default-information originate were kept; process ID, router IDs, and the "no 5506-X" claim were not. |
| 4 | ASA / DMZ / NAT | Modified | Addresses, PAT, static NAT, and routes were kept; 5505-style VLAN interfaces and nat/global/static syntax were replaced with object NAT on the 5506-X. |
| 5 | Sandbox ACL | Modified | SANDBOX-IN and Internet/DHCP access were kept; a single deny to 10.50.0.0/16 replaced Copilot's overlapping per-subnet list. |
| 6 | Wireless | Modified | One SSID and channels 1/6/11 were kept; WPA2-PSK AES was used instead of WPA1, with 7 APs instead of 8. |
