# GitHub Copilot Design Log

GitHub Copilot was used as a design assistant. Every answer was checked against the project requirements, subnet math (Python `ipaddress`), and what Cisco Packet Tracer actually supports. Nothing was accepted just because Copilot produced it.

Tool: GitHub Copilot Chat on github.com (Copilot Free)

## Interaction 1 - Endpoint count

**Date:**

**Prompt:**

> I am designing a campus network with three two-story buildings. Building A: 12 classrooms (Lab A 20 PCs, Lab B 10 PCs, 10 lecture rooms with 1 PC), 18 offices with 1 workstation and 1 network printer each. Building B: 10 classrooms (Lab C 15 PCs, 9 lecture rooms with 1 PC), 14 offices. Building C: 8 lecture classrooms with 1 PC, 11 offices. Count the wired endpoints per building and suggest how many 24-port access switches each floor needs if every floor has its own switch closet.

**Copilot recommendation summary:**

_(paste a short summary of what Copilot answered)_

**Decision (accepted/modified/rejected):**

**Technical reason:**


## Interaction 2 - VLSM addressing table

**Date:**

**Prompt:**

> Using 10.50.0.0/16 and VLSM, design subnets for these VLANs with about 50% growth: Computer Science 35 hosts, Engineering 34, Business 25, Mathematics and Science 18, Humanities 16, Arts and Communication 14, Administration 10, IT staff 6, IT Sandbox 2, servers 8, four wireless subnets (120, 100, 70 and 60 users), management subnets, a DMZ for 2 servers and four /30 point-to-point links. Give network, prefix, mask, gateway, usable range and broadcast for each, allocated largest first.

**Copilot recommendation summary:**

_(paste a short summary of what Copilot answered)_

**Decision (accepted/modified/rejected):**

**Technical reason:**


## Interaction 3 - OSPF design

**Date:**

**Prompt:**

> Write an OSPF design and Cisco IOS configuration for a core Catalyst 3650 and three Catalyst 3560 distribution switches connected with routed /30 links, where the core also has a default route to an ASA firewall. Should the ASA 5506-X run OSPF too in Cisco Packet Tracer?

**Copilot recommendation summary:**

_(paste a short summary of what Copilot answered)_

**Decision (accepted/modified/rejected):**

**Technical reason:**


## Interaction 4 - ASA firewall, DMZ and NAT

**Date:**

**Prompt:**

> Give me Cisco ASA 5506-X configuration for Packet Tracer with inside (10.50.4.194/30), outside (203.0.113.2/29) and dmz (10.50.4.185/29) interfaces. Internal 10.50.0.0/16 users need PAT to the Internet, and a DMZ web server 10.50.4.186 must be reachable from the Internet on HTTP as 203.0.113.3. Internal hosts must not be reachable from outside.

**Copilot recommendation summary:**

_(paste a short summary of what Copilot answered)_

**Decision (accepted/modified/rejected):**

**Technical reason:**


## Interaction 5 - ACL for the IT Sandbox

**Date:**

**Prompt:**

> Write a Cisco extended ACL for a 3560 switch SVI so the IT Sandbox subnet 10.50.4.112/28 cannot reach the Administration network, the server network, or any management network inside 10.50.0.0/16, but can still get a DHCP address from the switch and reach the Internet.

**Copilot recommendation summary:**

_(paste a short summary of what Copilot answered)_

**Decision (accepted/modified/rejected):**

**Technical reason:**


## Interaction 6 - Wireless AP plan

**Date:**

**Prompt:**

> Plan wireless coverage for three two-story buildings and an outdoor common area using Cisco Packet Tracer AccessPoint-PT devices with one campus-wide SSID. What is the strongest security option Packet Tracer supports, how many APs do I need, and which channels should I use?

**Copilot recommendation summary:**

_(paste a short summary of what Copilot answered)_

**Decision (accepted/modified/rejected):**

**Technical reason:**

## Summary of evaluation

| # | Topic | Decision | Main reason |
|---|---|---|---|
| 1 | Endpoint count | | |
| 2 | VLSM table | | |
| 3 | OSPF | | |
| 4 | ASA / DMZ / NAT | | |
| 5 | Sandbox ACL | | |
| 6 | Wireless | | |
