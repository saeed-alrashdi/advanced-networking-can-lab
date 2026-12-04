# Advanced Networking Lab: AI-Assisted Campus Area Network (CAN) Design

Semester project for Advanced Networking. The campus has three two-story academic buildings and an outdoor common area. The design was planned with GitHub Copilot as a design aid. Every Copilot answer was checked before use (see [copilot-design-log.md](copilot-design-log.md)). The network was built and tested in Cisco Packet Tracer.

| File | What it contains |
|---|---|
| [README.md](README.md) | This summary of the design |
| [copilot-design-log.md](copilot-design-log.md) | Copilot prompts, what it recommended, and what was accepted, changed or rejected |
| [ip-addressing.md](ip-addressing.md) | Full VLSM plan, per-subnet calculations, static addresses, VLAN table |
| [verification.md](verification.md) | 15 tests with expected and actual results |
| [configs/](configs/) | One configuration file per network device + GUI settings for servers, APs and laptops |
| [diagrams/](diagrams/) | Logical topology diagram and Packet Tracer topology screenshot |
| [screenshots/](screenshots/) | Test evidence (test-01.png ... test-15.png) |
| `campus-network.pkt` | Final Cisco Packet Tracer file |

![Logical topology](diagrams/logical-topology.png)

## 1. Campus design

The network uses a **hierarchical (core / distribution / access)** design.

- **Access layer:** one switch closet on every floor of every building. Each closet has one or two Catalyst 2960-24TT switches. A second switch is added where a floor needs more than 24 ports (Building A floors 1 and 2, Building B floor 2).
- **Distribution layer:** one Catalyst 3560-24PS multilayer switch per building (BLDGA-DIST1, BLDGB-DIST1, BLDGC-DIST1). It is the default gateway for that building's VLANs, hands out DHCP addresses and runs OSPF.
- **Core layer:** CORE-SW1, a Catalyst 3650-24PS in the Building A server room. It joins the three buildings, the server room and the firewall.
- **Edge:** CAMPUS-FW1 (ASA 5506-X) with inside, outside and DMZ zones, then EDGE-RTR1 (2911) to the Internet provider (ISP-RTR1, simulated).

| Building | Departments | Classrooms | Offices (workstation + network printer) | Computer labs |
|---|---|---|---|---|
| A (Administration / Technology) | Computer Science, Business, Administration, IT | 12 (Lab A, Lab B, 10 lecture rooms with 1 PC each) | 18 | Lab A = 20 PCs (A101), Lab B = 10 PCs (A102) |
| B | Engineering, Mathematics and Science | 10 (Lab C, 9 lecture rooms) | 14 | Lab C = 15 PCs (B101) |
| C | Humanities, Arts and Communication | 8 lecture rooms | 11 | - |
| Outdoor common area | all users | - | - | wireless only |

Building A also has the **server room** (core switch, firewall, edge router, server switch, servers, DMZ, UPS) and an **IT Sandbox** test bench.

## 2. Major network devices

| Role | Device name | Packet Tracer model |
|---|---|---|
| Edge router | EDGE-RTR1 | Cisco 2911 |
| Firewall | CAMPUS-FW1 | ASA 5506-X |
| Core switch | CORE-SW1 | Catalyst 3650-24PS |
| Distribution switches | BLDGA-DIST1, BLDGB-DIST1, BLDGC-DIST1 | Catalyst 3560-24PS |
| Access switches | BLDGA-F1-SW1, BLDGA-F1-SW2, BLDGA-F2-SW1, BLDGA-F2-SW2, BLDGB-F1-SW1, BLDGB-F2-SW1, BLDGB-F2-SW2, BLDGC-F1-SW1, BLDGC-F2-SW1 | Catalyst 2960-24TT |
| Server-room switch | SRV-SW1 | Catalyst 2960-24TT |
| DMZ switch | DMZ-SW1 | Catalyst 2960-24TT |
| Wireless access points | AP-A-F1-01, AP-A-F2-01, AP-B-F1-01, AP-B-F2-01, AP-C-F1-01, AP-C-F2-01, AP-OUTDOOR-01 | AccessPoint-PT |
| Servers | APP-SRV1, APP-SRV2, FILE-SRV1 (primary), FILE-BAK1 (backup), PRINT-SRV1, NAS1, DNS-SRV1 | Server-PT |
| Security | CAMPUS-FW1 (firewall), IDS-IPS1 (IDS/IPS sensor) | ASA 5506-X, Server-PT (labeled) |
| Admin access | KMS-ADMIN1 (keyboard/monitor admin console) | PC-PT |
| Power | UPS1 | label in the server room (no UPS device in Packet Tracer) |
| DMZ | WEB-DMZ1 (public HTML server), PROXY-DMZ1 | Server-PT |
| Simulated Internet | ISP-RTR1, ISP-SW1, INTERNET-HOST, EXT-WEB1 | 2911, 2960, PC-PT, Server-PT |

End devices: 45 lab PCs, 27 lecture-room PCs, 43 office workstations, 43 network printers, 2 IT Sandbox PCs, 4 wireless laptops.

## 3. VLAN strategy

Each department has its own VLAN. That separates broadcast traffic and lets security rules be applied per department. VLANs stay inside their own building, because buildings are joined by routed links rather than trunks.

| VLAN | Name | Network | Gateway | Built on |
|---|---|---|---|---|
| 101 | WLAN-A | 10.50.0.0/24 | 10.50.0.1 | BLDGA-DIST1 |
| 102 | WLAN-B | 10.50.1.0/24 | 10.50.1.1 | BLDGB-DIST1 |
| 103 | WLAN-C | 10.50.2.0/25 | 10.50.2.1 | BLDGC-DIST1 |
| 104 | WLAN-OUT | 10.50.2.128/25 | 10.50.2.129 | BLDGA-DIST1 |
| 10 | CS | 10.50.3.0/26 | 10.50.3.1 | BLDGA-DIST1 |
| 60 | ENGINEERING | 10.50.3.64/26 | 10.50.3.65 | BLDGB-DIST1 |
| 20 | BUSINESS | 10.50.3.128/26 | 10.50.3.129 | BLDGA-DIST1 |
| 70 | MATH-SCI | 10.50.3.192/27 | 10.50.3.193 | BLDGB-DIST1 |
| 80 | HUMANITIES | 10.50.3.224/27 | 10.50.3.225 | BLDGC-DIST1 |
| 90 | ARTS-COMM | 10.50.4.0/27 | 10.50.4.1 | BLDGC-DIST1 |
| 30 | ADMIN | 10.50.4.32/27 | 10.50.4.33 | BLDGA-DIST1 |
| 200 | SERVERS | 10.50.4.64/27 | 10.50.4.65 | CORE-SW1 |
| 40 | IT-STAFF | 10.50.4.96/28 | 10.50.4.97 | BLDGA-DIST1 |
| 50 | IT-SANDBOX | 10.50.4.112/28 | 10.50.4.113 | BLDGA-DIST1 |
| 990 | MGMT-CORE | 10.50.4.128/28 | 10.50.4.129 | CORE-SW1 |
| 991 | MGMT-A | 10.50.4.144/28 | 10.50.4.145 | BLDGA-DIST1 |
| 992 | MGMT-B | 10.50.4.160/28 | 10.50.4.161 | BLDGB-DIST1 |
| 993 | MGMT-C | 10.50.4.176/29 | 10.50.4.177 | BLDGC-DIST1 |

Trunks between access and distribution switches use 802.1Q with **native VLAN 999** (no hosts) and an **allowed-VLAN list**, so only the VLANs used on that floor cross the link. Unused switch ports are moved to VLAN 999 and shut down.

## 4. Addressing strategy

- The campus block is **10.50.0.0/16**, divided with **VLSM**. The largest subnets are allocated first: wireless /24 and /25, departments /26 and /27, small groups /28 and /29, routed links /30.
- Subnet size = today's devices + growth (50% for most, more for servers, management and the sandbox) + 1 gateway, rounded up to a power of two.
- The **gateway is always the first usable address**. The first 5 addresses of every DHCP subnet are excluded.
- **DHCP** (on the distribution switches) is used for PCs, printers and laptops. **Static** addresses are used for servers, switches' management interfaces, the DMZ and all routed links.
- Used space: 10.50.0.0 to 10.50.4.207. Everything after that is free for growth. Full details: [ip-addressing.md](ip-addressing.md).

## 5. Routing protocol

- **OSPF, process 1, single area 0** runs on CORE-SW1 and the three distribution switches over routed /30 links (router IDs 1.1.1.1, 2.2.2.2, 3.3.3.3, 4.4.4.4).
- `passive-interface default` stops OSPF hellos on user VLANs. Only the backbone links form neighbors.
- CORE-SW1 has a static default route to CAMPUS-FW1 and advertises it into OSPF (`default-information originate`). Every building learns the way to the Internet automatically.
- CAMPUS-FW1 uses static routes: 0.0.0.0/0 to EDGE-RTR1, and 10.50.0.0/16 back to CORE-SW1. The Packet Tracer ASA does not reliably run OSPF, so static routes were chosen (a validated Copilot correction).
- EDGE-RTR1 has a default route to the ISP. The ISP has a route back to the campus public block 203.0.113.0/29.

## 6. Wireless design

- **One SSID everywhere: `CAMPUS-WIFI`**, secured with **WPA2-PSK using AES**. That is the strongest personal-mode option that both the Packet Tracer AccessPoint-PT and the WPC300N laptop card support. A real campus would use WPA2/WPA3-Enterprise with a RADIUS server (802.1X).
- Access points on **both floors of every building** plus **AP-OUTDOOR-01** for the outdoor common area: 7 APs.
- Non-overlapping channels 1, 6 and 11 are used so neighbouring APs do not interfere.
- Each building has its own wireless VLAN and subnet (WLAN-A/B/C, WLAN-OUT). Users roam on one SSID, but broadcasts stay small.

## 7. Internet connection

CAMPUS-FW1 outside (203.0.113.2/29) -> EDGE-RTR1 -> ISP-RTR1 -> simulated Internet 192.0.2.0/24. **PAT** on the firewall translates all internal 10.50.0.0/16 traffic to the firewall's outside address. Internal users can reach Internet hosts. Internet hosts cannot start connections to internal hosts. Known issue: the firewall outside link to EDGE-RTR1 stays down in Packet Tracer, so the Internet tests failed. Details are in [verification.md](verification.md).

## 8. DMZ design

- The DMZ is a separate firewall zone (`dmz`, security level 50, 10.50.4.184/29) with **WEB-DMZ1** (public HTML server) and **PROXY-DMZ1**.
- **Static NAT** publishes WEB-DMZ1 as **203.0.113.3**. ACL `OUTSIDE-IN` allows only HTTP (TCP 80) and ping to WEB-DMZ1 from the Internet. The rest of the DMZ subnet (DMZ-NET 10.50.4.184/29) is translated dynamically to the outside interface, so DMZ hosts can also reach the Internet.
- Inside users can reach the DMZ (100 -> 50). The DMZ cannot start connections to inside (50 -> 100 is blocked). A hacked web server therefore cannot reach the file servers.

## 9. Security strategy

| Control | Where | What it does |
|---|---|---|
| Stateful firewall with 3 zones | CAMPUS-FW1 | Inside 100 / DMZ 50 / outside 0; only return traffic and published web traffic come in |
| NAT/PAT | CAMPUS-FW1 | Hides private addresses |
| IT Sandbox isolation | ACL `SANDBOX-IN` on BLDGA-DIST1 VLAN 50 | Sandbox cannot reach any 10.50.0.0/16 network (servers, Administration, management), only the Internet |
| Management access control | ACL 10 on every switch/router VTY line | SSH only, and only from IT staff (VLAN 40) and the KMS admin console (VLAN 990) |
| SSH v2 instead of Telnet | all switches and EDGE-RTR1 | Encrypted management |
| Separate management VLANs | 990-993 | Switch management is not on user VLANs |
| Native VLAN 999 + allowed lists | all trunks | Prevents VLAN hopping |
| Unused ports shut down in VLAN 999 | all switches | Nobody can plug into a spare port |
| PortFast + BPDU Guard on access ports | access switches | Faster connections, blocks rogue switches |
| WPA2-PSK AES | all APs | Encrypted wireless |
| IDS/IPS sensor | IDS-IPS1 on the server segment | Represents the hardware IDS/IPS monitoring the server room (Packet Tracer has no stand-alone IDS appliance) |
| Physical | server room, UPS1 | Locked room, power protection |

Passwords in the configs (`cisco123`, `CampusLab2026`) are lab-only placeholders.

## Packet Tracer limitations and how they were handled

| Limitation | How it was handled |
|---|---|
| No UPS, KVM/KMS or stand-alone IDS/IPS device | UPS1 is a labeled note; KMS-ADMIN1 is a PC on the management VLAN; IDS-IPS1 is a labeled Server-PT |
| Servers have no proxy service | PROXY-DMZ1 is a labeled Server-PT in the DMZ |
| ASA 5506-X does not reliably run OSPF in Packet Tracer | Static routes on the ASA + default route redistributed by CORE-SW1 |
| WPA3 / 802.1X Enterprise need extra support (laptop card, RADIUS server) | WPA2-PSK AES used; WPA2/WPA3-Enterprise with RADIUS recommended for production |
| Backbone fiber | Copper Gigabit links in Packet Tracer; single-mode fiber between buildings in a real campus |
| Single core and single uplinks | Spare Gi0/2 ports on each distribution switch are reserved for a second core switch (future redundancy) |

## How to rebuild

Follow `configs/` in this order: ISP-RTR1, EDGE-RTR1, CAMPUS-FW1, CORE-SW1, SRV-SW1, DMZ-SW1, the three distribution switches, then the access switches. Server, AP and laptop settings are in [configs/end-devices-gui-settings.md](configs/end-devices-gui-settings.md).
