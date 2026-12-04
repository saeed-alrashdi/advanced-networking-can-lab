# IPv4 Addressing Plan (CIDR + VLSM)

Campus block: **10.50.0.0/16**. We sized each subnet from the real device count plus growth, then allocated **largest first** so there are no gaps and no overlaps. Everything from **10.50.4.208** to **10.50.255.255** is still free for later growth.

Method we used for every subnet:

1. Count today's devices that need an address.
2. Add growth (usually 50%) and round up.
3. Add 1 address for the default gateway (not for point-to-point links).
4. Add 2 for the network and broadcast addresses, then find the smallest power of 2 that fits. That gives the host bits.
5. Prefix = 32 - host bits. Mask comes from the prefix.

I checked the plan for overlaps, and that every gateway and static address sits inside its subnet. No network or broadcast address was assigned to a device.

## Summary table

| VLAN | Name / Purpose | Network | CIDR | Subnet mask | Gateway | Usable range | Broadcast |
|---|---|---|---|---|---|---|---|
| 101 | **WLAN-A** - Wireless users, Building A (SSID CAMPUS-WIFI) | 10.50.0.0 | /24 | 255.255.255.0 | 10.50.0.1 | 10.50.0.1 - 10.50.0.254 | 10.50.0.255 |
| 102 | **WLAN-B** - Wireless users, Building B (SSID CAMPUS-WIFI) | 10.50.1.0 | /24 | 255.255.255.0 | 10.50.1.1 | 10.50.1.1 - 10.50.1.254 | 10.50.1.255 |
| 103 | **WLAN-C** - Wireless users, Building C (SSID CAMPUS-WIFI) | 10.50.2.0 | /25 | 255.255.255.128 | 10.50.2.1 | 10.50.2.1 - 10.50.2.126 | 10.50.2.127 |
| 104 | **WLAN-OUT** - Wireless users, outdoor common area | 10.50.2.128 | /25 | 255.255.255.128 | 10.50.2.129 | 10.50.2.129 - 10.50.2.254 | 10.50.2.255 |
| 10 | **CS** - Computer Science department (Lab A, rooms, offices) | 10.50.3.0 | /26 | 255.255.255.192 | 10.50.3.1 | 10.50.3.1 - 10.50.3.62 | 10.50.3.63 |
| 60 | **ENGINEERING** - Engineering department (Lab C, rooms, offices) | 10.50.3.64 | /26 | 255.255.255.192 | 10.50.3.65 | 10.50.3.65 - 10.50.3.126 | 10.50.3.127 |
| 20 | **BUSINESS** - Business department (Lab B, rooms, offices) | 10.50.3.128 | /26 | 255.255.255.192 | 10.50.3.129 | 10.50.3.129 - 10.50.3.190 | 10.50.3.191 |
| 70 | **MATH-SCI** - Mathematics and Science department | 10.50.3.192 | /27 | 255.255.255.224 | 10.50.3.193 | 10.50.3.193 - 10.50.3.222 | 10.50.3.223 |
| 80 | **HUMANITIES** - Humanities department | 10.50.3.224 | /27 | 255.255.255.224 | 10.50.3.225 | 10.50.3.225 - 10.50.3.254 | 10.50.3.255 |
| 90 | **ARTS-COMM** - Arts and Communication department | 10.50.4.0 | /27 | 255.255.255.224 | 10.50.4.1 | 10.50.4.1 - 10.50.4.30 | 10.50.4.31 |
| 30 | **ADMIN** - Administration offices | 10.50.4.32 | /27 | 255.255.255.224 | 10.50.4.33 | 10.50.4.33 - 10.50.4.62 | 10.50.4.63 |
| 200 | **SERVERS** - Server room: app, file, backup, print, NAS, DNS, IDS | 10.50.4.64 | /27 | 255.255.255.224 | 10.50.4.65 | 10.50.4.65 - 10.50.4.94 | 10.50.4.95 |
| 40 | **IT-STAFF** - IT department staff workstations and printers | 10.50.4.96 | /28 | 255.255.255.240 | 10.50.4.97 | 10.50.4.97 - 10.50.4.110 | 10.50.4.111 |
| 50 | **IT-SANDBOX** - IT Sandbox (isolated test network) | 10.50.4.112 | /28 | 255.255.255.240 | 10.50.4.113 | 10.50.4.113 - 10.50.4.126 | 10.50.4.127 |
| 990 | **MGMT-CORE** - Management: server-room switch + KMS admin console | 10.50.4.128 | /28 | 255.255.255.240 | 10.50.4.129 | 10.50.4.129 - 10.50.4.142 | 10.50.4.143 |
| 991 | **MGMT-A** - Management: Building A access switches | 10.50.4.144 | /28 | 255.255.255.240 | 10.50.4.145 | 10.50.4.145 - 10.50.4.158 | 10.50.4.159 |
| 992 | **MGMT-B** - Management: Building B access switches | 10.50.4.160 | /28 | 255.255.255.240 | 10.50.4.161 | 10.50.4.161 - 10.50.4.174 | 10.50.4.175 |
| 993 | **MGMT-C** - Management: Building C access switches | 10.50.4.176 | /29 | 255.255.255.248 | 10.50.4.177 | 10.50.4.177 - 10.50.4.182 | 10.50.4.183 |
| - | **DMZ** - DMZ: WEB-DMZ1 and PROXY-DMZ1 (ASA dmz interface) | 10.50.4.184 | /29 | 255.255.255.248 | 10.50.4.185 (ASA dmz) | 10.50.4.185 - 10.50.4.190 | 10.50.4.191 |
| - | **P2P-FW-CORE** - Routed link CAMPUS-FW1 inside <-> CORE-SW1 | 10.50.4.192 | /30 | 255.255.255.252 | n/a (routed link) | 10.50.4.193 - 10.50.4.194 | 10.50.4.195 |
| - | **P2P-CORE-A** - Routed link CORE-SW1 <-> BLDGA-DIST1 | 10.50.4.196 | /30 | 255.255.255.252 | n/a (routed link) | 10.50.4.197 - 10.50.4.198 | 10.50.4.199 |
| - | **P2P-CORE-B** - Routed link CORE-SW1 <-> BLDGB-DIST1 (fiber in real campus) | 10.50.4.200 | /30 | 255.255.255.252 | n/a (routed link) | 10.50.4.201 - 10.50.4.202 | 10.50.4.203 |
| - | **P2P-CORE-C** - Routed link CORE-SW1 <-> BLDGC-DIST1 (fiber in real campus) | 10.50.4.204 | /30 | 255.255.255.252 | n/a (routed link) | 10.50.4.205 - 10.50.4.206 | 10.50.4.207 |

Outside / simulated Internet (documentation ranges, not part of the campus block):

| Name | Purpose | Network | CIDR | Mask | Usable range | Broadcast |
|---|---|---|---|---|---|---|
| OUTSIDE-EDGE | CAMPUS-FW1 outside <-> EDGE-RTR1 (public block, .3 = WEB-DMZ1 static NAT) | 203.0.113.0 | /29 | 255.255.255.248 | 203.0.113.1 - 203.0.113.6 | 203.0.113.7 |
| EDGE-ISP | EDGE-RTR1 <-> ISP-RTR1 | 198.51.100.0 | /30 | 255.255.255.252 | 198.51.100.1 - 198.51.100.2 | 198.51.100.3 |
| INTERNET-LAN | Simulated Internet: INTERNET-HOST and EXT-WEB1 | 192.0.2.0 | /24 | 255.255.255.0 | 192.0.2.1 - 192.0.2.254 | 192.0.2.255 |

## Per-subnet calculations

### WLAN-A (VLAN 101)

- Purpose: Wireless users, Building A (SSID CAMPUS-WIFI) (Bldg A)
- Hosts today: 120
- Growth allowance: 50% -> 180 hosts + 1 gateway = 181 addresses needed
- Host bits: 2^8 = 256 addresses, 254 usable (>= 181); 2^7 - 2 = 126 would be too small
- Prefix: /24   Mask: 255.255.255.0   Wildcard: 0.0.0.255
- Network: 10.50.0.0   First usable: 10.50.0.1   Last usable: 10.50.0.254   Broadcast: 10.50.0.255
- Gateway: 10.50.0.1
- DHCP pool on BLDGA-DIST1: 10.50.0.6 - 10.50.0.254 (excluded 10.50.0.1 - 10.50.0.5 for gateway/reserved)

### WLAN-B (VLAN 102)

- Purpose: Wireless users, Building B (SSID CAMPUS-WIFI) (Bldg B)
- Hosts today: 100
- Growth allowance: 50% -> 150 hosts + 1 gateway = 151 addresses needed
- Host bits: 2^8 = 256 addresses, 254 usable (>= 151); 2^7 - 2 = 126 would be too small
- Prefix: /24   Mask: 255.255.255.0   Wildcard: 0.0.0.255
- Network: 10.50.1.0   First usable: 10.50.1.1   Last usable: 10.50.1.254   Broadcast: 10.50.1.255
- Gateway: 10.50.1.1
- DHCP pool on BLDGB-DIST1: 10.50.1.6 - 10.50.1.254 (excluded 10.50.1.1 - 10.50.1.5 for gateway/reserved)

### WLAN-C (VLAN 103)

- Purpose: Wireless users, Building C (SSID CAMPUS-WIFI) (Bldg C)
- Hosts today: 70
- Growth allowance: 50% -> 105 hosts + 1 gateway = 106 addresses needed
- Host bits: 2^7 = 128 addresses, 126 usable (>= 106); 2^6 - 2 = 62 would be too small
- Prefix: /25   Mask: 255.255.255.128   Wildcard: 0.0.0.127
- Network: 10.50.2.0   First usable: 10.50.2.1   Last usable: 10.50.2.126   Broadcast: 10.50.2.127
- Gateway: 10.50.2.1
- DHCP pool on BLDGC-DIST1: 10.50.2.6 - 10.50.2.126 (excluded 10.50.2.1 - 10.50.2.5 for gateway/reserved)

### WLAN-OUT (VLAN 104)

- Purpose: Wireless users, outdoor common area (Outdoor)
- Hosts today: 60
- Growth allowance: 50% -> 90 hosts + 1 gateway = 91 addresses needed
- Host bits: 2^7 = 128 addresses, 126 usable (>= 91); 2^6 - 2 = 62 would be too small
- Prefix: /25   Mask: 255.255.255.128   Wildcard: 0.0.0.127
- Network: 10.50.2.128   First usable: 10.50.2.129   Last usable: 10.50.2.254   Broadcast: 10.50.2.255
- Gateway: 10.50.2.129
- DHCP pool on BLDGA-DIST1: 10.50.2.134 - 10.50.2.254 (excluded 10.50.2.129 - 10.50.2.133 for gateway/reserved)

### CS (VLAN 10)

- Purpose: Computer Science department (Lab A, rooms, offices) (Bldg A)
- Hosts today: 35
- Growth allowance: 50% -> 53 hosts + 1 gateway = 54 addresses needed
- Host bits: 2^6 = 64 addresses, 62 usable (>= 54); 2^5 - 2 = 30 would be too small
- Prefix: /26   Mask: 255.255.255.192   Wildcard: 0.0.0.63
- Network: 10.50.3.0   First usable: 10.50.3.1   Last usable: 10.50.3.62   Broadcast: 10.50.3.63
- Gateway: 10.50.3.1
- DHCP pool on BLDGA-DIST1: 10.50.3.6 - 10.50.3.62 (excluded 10.50.3.1 - 10.50.3.5 for gateway/reserved)

### ENGINEERING (VLAN 60)

- Purpose: Engineering department (Lab C, rooms, offices) (Bldg B)
- Hosts today: 34
- Growth allowance: 50% -> 51 hosts + 1 gateway = 52 addresses needed
- Host bits: 2^6 = 64 addresses, 62 usable (>= 52); 2^5 - 2 = 30 would be too small
- Prefix: /26   Mask: 255.255.255.192   Wildcard: 0.0.0.63
- Network: 10.50.3.64   First usable: 10.50.3.65   Last usable: 10.50.3.126   Broadcast: 10.50.3.127
- Gateway: 10.50.3.65
- DHCP pool on BLDGB-DIST1: 10.50.3.70 - 10.50.3.126 (excluded 10.50.3.65 - 10.50.3.69 for gateway/reserved)

### BUSINESS (VLAN 20)

- Purpose: Business department (Lab B, rooms, offices) (Bldg A)
- Hosts today: 25
- Growth allowance: 50% -> 38 hosts + 1 gateway = 39 addresses needed
- Host bits: 2^6 = 64 addresses, 62 usable (>= 39); 2^5 - 2 = 30 would be too small
- Prefix: /26   Mask: 255.255.255.192   Wildcard: 0.0.0.63
- Network: 10.50.3.128   First usable: 10.50.3.129   Last usable: 10.50.3.190   Broadcast: 10.50.3.191
- Gateway: 10.50.3.129
- DHCP pool on BLDGA-DIST1: 10.50.3.134 - 10.50.3.190 (excluded 10.50.3.129 - 10.50.3.133 for gateway/reserved)

### MATH-SCI (VLAN 70)

- Purpose: Mathematics and Science department (Bldg B)
- Hosts today: 18
- Growth allowance: 50% -> 27 hosts + 1 gateway = 28 addresses needed
- Host bits: 2^5 = 32 addresses, 30 usable (>= 28); 2^4 - 2 = 14 would be too small
- Prefix: /27   Mask: 255.255.255.224   Wildcard: 0.0.0.31
- Network: 10.50.3.192   First usable: 10.50.3.193   Last usable: 10.50.3.222   Broadcast: 10.50.3.223
- Gateway: 10.50.3.193
- DHCP pool on BLDGB-DIST1: 10.50.3.198 - 10.50.3.222 (excluded 10.50.3.193 - 10.50.3.197 for gateway/reserved)

### HUMANITIES (VLAN 80)

- Purpose: Humanities department (Bldg C)
- Hosts today: 16
- Growth allowance: 50% -> 24 hosts + 1 gateway = 25 addresses needed
- Host bits: 2^5 = 32 addresses, 30 usable (>= 25); 2^4 - 2 = 14 would be too small
- Prefix: /27   Mask: 255.255.255.224   Wildcard: 0.0.0.31
- Network: 10.50.3.224   First usable: 10.50.3.225   Last usable: 10.50.3.254   Broadcast: 10.50.3.255
- Gateway: 10.50.3.225
- DHCP pool on BLDGC-DIST1: 10.50.3.230 - 10.50.3.254 (excluded 10.50.3.225 - 10.50.3.229 for gateway/reserved)

### ARTS-COMM (VLAN 90)

- Purpose: Arts and Communication department (Bldg C)
- Hosts today: 14
- Growth allowance: 50% -> 21 hosts + 1 gateway = 22 addresses needed
- Host bits: 2^5 = 32 addresses, 30 usable (>= 22); 2^4 - 2 = 14 would be too small
- Prefix: /27   Mask: 255.255.255.224   Wildcard: 0.0.0.31
- Network: 10.50.4.0   First usable: 10.50.4.1   Last usable: 10.50.4.30   Broadcast: 10.50.4.31
- Gateway: 10.50.4.1
- DHCP pool on BLDGC-DIST1: 10.50.4.6 - 10.50.4.30 (excluded 10.50.4.1 - 10.50.4.5 for gateway/reserved)

### ADMIN (VLAN 30)

- Purpose: Administration offices (Bldg A)
- Hosts today: 10
- Growth allowance: 50% -> 15 hosts + 1 gateway = 16 addresses needed
- Host bits: 2^5 = 32 addresses, 30 usable (>= 16); 2^4 - 2 = 14 would be too small
- Prefix: /27   Mask: 255.255.255.224   Wildcard: 0.0.0.31
- Network: 10.50.4.32   First usable: 10.50.4.33   Last usable: 10.50.4.62   Broadcast: 10.50.4.63
- Gateway: 10.50.4.33
- DHCP pool on BLDGA-DIST1: 10.50.4.38 - 10.50.4.62 (excluded 10.50.4.33 - 10.50.4.37 for gateway/reserved)

### SERVERS (VLAN 200)

- Purpose: Server room: app, file, backup, print, NAS, DNS, IDS (Bldg A server room)
- Hosts today: 8
- Growth allowance: 100% -> 16 hosts + 1 gateway = 17 addresses needed
- Host bits: 2^5 = 32 addresses, 30 usable (>= 17); 2^4 - 2 = 14 would be too small
- Prefix: /27   Mask: 255.255.255.224   Wildcard: 0.0.0.31
- Network: 10.50.4.64   First usable: 10.50.4.65   Last usable: 10.50.4.94   Broadcast: 10.50.4.95
- Gateway: 10.50.4.65
- Addressing: static (infrastructure / servers)

### IT-STAFF (VLAN 40)

- Purpose: IT department staff workstations and printers (Bldg A)
- Hosts today: 6
- Growth allowance: 50% -> 9 hosts + 1 gateway = 10 addresses needed
- Host bits: 2^4 = 16 addresses, 14 usable (>= 10); 2^3 - 2 = 6 would be too small
- Prefix: /28   Mask: 255.255.255.240   Wildcard: 0.0.0.15
- Network: 10.50.4.96   First usable: 10.50.4.97   Last usable: 10.50.4.110   Broadcast: 10.50.4.111
- Gateway: 10.50.4.97
- DHCP pool on BLDGA-DIST1: 10.50.4.102 - 10.50.4.110 (excluded 10.50.4.97 - 10.50.4.101 for gateway/reserved)

### IT-SANDBOX (VLAN 50)

- Purpose: IT Sandbox (isolated test network) (Bldg A)
- Hosts today: 2
- Growth allowance: 300% -> 8 hosts + 1 gateway = 9 addresses needed
- Host bits: 2^4 = 16 addresses, 14 usable (>= 9); 2^3 - 2 = 6 would be too small
- Prefix: /28   Mask: 255.255.255.240   Wildcard: 0.0.0.15
- Network: 10.50.4.112   First usable: 10.50.4.113   Last usable: 10.50.4.126   Broadcast: 10.50.4.127
- Gateway: 10.50.4.113
- DHCP pool on BLDGA-DIST1: 10.50.4.118 - 10.50.4.126 (excluded 10.50.4.113 - 10.50.4.117 for gateway/reserved)

### MGMT-CORE (VLAN 990)

- Purpose: Management: server-room switch + KMS admin console (Bldg A server room)
- Hosts today: 2
- Growth allowance: 300% -> 8 hosts + 1 gateway = 9 addresses needed
- Host bits: 2^4 = 16 addresses, 14 usable (>= 9); 2^3 - 2 = 6 would be too small
- Prefix: /28   Mask: 255.255.255.240   Wildcard: 0.0.0.15
- Network: 10.50.4.128   First usable: 10.50.4.129   Last usable: 10.50.4.142   Broadcast: 10.50.4.143
- Gateway: 10.50.4.129
- Addressing: static (infrastructure / servers)

### MGMT-A (VLAN 991)

- Purpose: Management: Building A access switches (Bldg A)
- Hosts today: 4
- Growth allowance: 50% -> 6 hosts + 1 gateway = 7 addresses needed
- Host bits: 2^4 = 16 addresses, 14 usable (>= 7); 2^3 - 2 = 6 would be too small
- Prefix: /28   Mask: 255.255.255.240   Wildcard: 0.0.0.15
- Network: 10.50.4.144   First usable: 10.50.4.145   Last usable: 10.50.4.158   Broadcast: 10.50.4.159
- Gateway: 10.50.4.145
- Addressing: static (infrastructure / servers)

### MGMT-B (VLAN 992)

- Purpose: Management: Building B access switches (Bldg B)
- Hosts today: 3
- Growth allowance: 100% -> 6 hosts + 1 gateway = 7 addresses needed
- Host bits: 2^4 = 16 addresses, 14 usable (>= 7); 2^3 - 2 = 6 would be too small
- Prefix: /28   Mask: 255.255.255.240   Wildcard: 0.0.0.15
- Network: 10.50.4.160   First usable: 10.50.4.161   Last usable: 10.50.4.174   Broadcast: 10.50.4.175
- Gateway: 10.50.4.161
- Addressing: static (infrastructure / servers)

### MGMT-C (VLAN 993)

- Purpose: Management: Building C access switches (Bldg C)
- Hosts today: 2
- Growth allowance: 50% -> 3 hosts + 1 gateway = 4 addresses needed
- Host bits: 2^3 = 8 addresses, 6 usable (>= 4); 2^2 - 2 = 2 would be too small
- Prefix: /29   Mask: 255.255.255.248   Wildcard: 0.0.0.7
- Network: 10.50.4.176   First usable: 10.50.4.177   Last usable: 10.50.4.182   Broadcast: 10.50.4.183
- Gateway: 10.50.4.177
- Addressing: static (infrastructure / servers)

### DMZ

- Purpose: DMZ: WEB-DMZ1 and PROXY-DMZ1 (ASA dmz interface) (Bldg A server room)
- Hosts today: 2
- Growth allowance: 50% -> 3 hosts + 1 gateway = 4 addresses needed
- Host bits: 2^3 = 8 addresses, 6 usable (>= 4); 2^2 - 2 = 2 would be too small
- Prefix: /29   Mask: 255.255.255.248   Wildcard: 0.0.0.7
- Network: 10.50.4.184   First usable: 10.50.4.185   Last usable: 10.50.4.190   Broadcast: 10.50.4.191
- Gateway: 10.50.4.185 (CAMPUS-FW1 dmz)
- Addressing: static (infrastructure / servers)

### P2P-FW-CORE

- Purpose: Routed link CAMPUS-FW1 inside <-> CORE-SW1 (Infrastructure)
- Hosts today: 2
- Growth allowance: 0% -> 2 hosts
- Host bits: 2^2 = 4 addresses, 2 usable (>= 2)
- Prefix: /30   Mask: 255.255.255.252   Wildcard: 0.0.0.3
- Network: 10.50.4.192   First usable: 10.50.4.193   Last usable: 10.50.4.194   Broadcast: 10.50.4.195
- Gateway: n/a (two router interfaces, no gateway)
- Addressing: static (infrastructure / servers)

### P2P-CORE-A

- Purpose: Routed link CORE-SW1 <-> BLDGA-DIST1 (Infrastructure)
- Hosts today: 2
- Growth allowance: 0% -> 2 hosts
- Host bits: 2^2 = 4 addresses, 2 usable (>= 2)
- Prefix: /30   Mask: 255.255.255.252   Wildcard: 0.0.0.3
- Network: 10.50.4.196   First usable: 10.50.4.197   Last usable: 10.50.4.198   Broadcast: 10.50.4.199
- Gateway: n/a (two router interfaces, no gateway)
- Addressing: static (infrastructure / servers)

### P2P-CORE-B

- Purpose: Routed link CORE-SW1 <-> BLDGB-DIST1 (fiber in real campus) (Infrastructure)
- Hosts today: 2
- Growth allowance: 0% -> 2 hosts
- Host bits: 2^2 = 4 addresses, 2 usable (>= 2)
- Prefix: /30   Mask: 255.255.255.252   Wildcard: 0.0.0.3
- Network: 10.50.4.200   First usable: 10.50.4.201   Last usable: 10.50.4.202   Broadcast: 10.50.4.203
- Gateway: n/a (two router interfaces, no gateway)
- Addressing: static (infrastructure / servers)

### P2P-CORE-C

- Purpose: Routed link CORE-SW1 <-> BLDGC-DIST1 (fiber in real campus) (Infrastructure)
- Hosts today: 2
- Growth allowance: 0% -> 2 hosts
- Host bits: 2^2 = 4 addresses, 2 usable (>= 2)
- Prefix: /30   Mask: 255.255.255.252   Wildcard: 0.0.0.3
- Network: 10.50.4.204   First usable: 10.50.4.205   Last usable: 10.50.4.206   Broadcast: 10.50.4.207
- Gateway: n/a (two router interfaces, no gateway)
- Addressing: static (infrastructure / servers)

## Static address assignments

| Device / interface | IPv4 address | Network |
|---|---|---|
| CORE-SW1 Gi1/0/1 | 10.50.4.193 | P2P-FW-CORE |
| CAMPUS-FW1 inside G1/2 | 10.50.4.194 | P2P-FW-CORE |
| CORE-SW1 Gi1/0/2 | 10.50.4.197 | P2P-CORE-A |
| BLDGA-DIST1 Gi0/1 | 10.50.4.198 | P2P-CORE-A |
| CORE-SW1 Gi1/0/3 | 10.50.4.201 | P2P-CORE-B |
| BLDGB-DIST1 Gi0/1 | 10.50.4.202 | P2P-CORE-B |
| CORE-SW1 Gi1/0/4 | 10.50.4.205 | P2P-CORE-C |
| BLDGC-DIST1 Gi0/1 | 10.50.4.206 | P2P-CORE-C |
| APP-SRV1 | 10.50.4.66 | SERVERS |
| APP-SRV2 | 10.50.4.67 | SERVERS |
| FILE-SRV1 | 10.50.4.68 | SERVERS |
| FILE-BAK1 | 10.50.4.69 | SERVERS |
| PRINT-SRV1 | 10.50.4.70 | SERVERS |
| NAS1 | 10.50.4.71 | SERVERS |
| DNS-SRV1 | 10.50.4.72 | SERVERS |
| IDS-IPS1 | 10.50.4.73 | SERVERS |
| SRV-SW1 (VLAN 990) | 10.50.4.130 | MGMT-CORE |
| KMS-ADMIN1 | 10.50.4.135 | MGMT-CORE |
| BLDGA-F1-SW1 (VLAN 991) | 10.50.4.146 | MGMT-A |
| BLDGA-F1-SW2 (VLAN 991) | 10.50.4.147 | MGMT-A |
| BLDGA-F2-SW1 (VLAN 991) | 10.50.4.148 | MGMT-A |
| BLDGA-F2-SW2 (VLAN 991) | 10.50.4.149 | MGMT-A |
| BLDGB-F1-SW1 (VLAN 992) | 10.50.4.162 | MGMT-B |
| BLDGB-F2-SW1 (VLAN 992) | 10.50.4.163 | MGMT-B |
| BLDGB-F2-SW2 (VLAN 992) | 10.50.4.164 | MGMT-B |
| BLDGC-F1-SW1 (VLAN 993) | 10.50.4.178 | MGMT-C |
| BLDGC-F2-SW1 (VLAN 993) | 10.50.4.179 | MGMT-C |
| CAMPUS-FW1 dmz G1/3 | 10.50.4.185 | DMZ |
| WEB-DMZ1 | 10.50.4.186 | DMZ |
| PROXY-DMZ1 | 10.50.4.187 | DMZ |
| EDGE-RTR1 G0/0 | 203.0.113.1 | OUTSIDE-EDGE |
| CAMPUS-FW1 outside G1/1 | 203.0.113.2 | OUTSIDE-EDGE |
| WEB-DMZ1 public (static NAT) | 203.0.113.3 | OUTSIDE-EDGE |
| ISP-RTR1 G0/0 | 198.51.100.1 | EDGE-ISP |
| EDGE-RTR1 G0/1 | 198.51.100.2 | EDGE-ISP |
| ISP-RTR1 G0/1 | 192.0.2.1 | INTERNET-LAN |
| INTERNET-HOST | 192.0.2.10 | INTERNET-LAN |
| EXT-WEB1 | 192.0.2.20 | INTERNET-LAN |

## VLAN design

| VLAN | Name | Where it exists | Gateway device |
|---|---|---|---|
| 101 | WLAN-A | Bldg A | BLDGA-DIST1 |
| 102 | WLAN-B | Bldg B | BLDGB-DIST1 |
| 103 | WLAN-C | Bldg C | BLDGC-DIST1 |
| 104 | WLAN-OUT | Outdoor | BLDGA-DIST1 |
| 10 | CS | Bldg A | BLDGA-DIST1 |
| 60 | ENGINEERING | Bldg B | BLDGB-DIST1 |
| 20 | BUSINESS | Bldg A | BLDGA-DIST1 |
| 70 | MATH-SCI | Bldg B | BLDGB-DIST1 |
| 80 | HUMANITIES | Bldg C | BLDGC-DIST1 |
| 90 | ARTS-COMM | Bldg C | BLDGC-DIST1 |
| 30 | ADMIN | Bldg A | BLDGA-DIST1 |
| 200 | SERVERS | Bldg A server room | CORE-SW1 |
| 40 | IT-STAFF | Bldg A | BLDGA-DIST1 |
| 50 | IT-SANDBOX | Bldg A | BLDGA-DIST1 |
| 990 | MGMT-CORE | Bldg A server room | CORE-SW1 |
| 991 | MGMT-A | Bldg A | BLDGA-DIST1 |
| 992 | MGMT-B | Bldg B | BLDGB-DIST1 |
| 993 | MGMT-C | Bldg C | BLDGC-DIST1 |
| 999 | NATIVE-UNUSED | all trunks (native VLAN, no hosts) and parked unused ports | none |

- VLANs stay inside one building. We joined the buildings with routed /30 links, so a broadcast problem in one building should not spread to another.
- One SSID (CAMPUS-WIFI) is used everywhere, but each building has its own wireless subnet. That keeps the wireless broadcasts smaller.
- Native VLAN on every trunk is 999 (unused), to reduce VLAN hopping.
