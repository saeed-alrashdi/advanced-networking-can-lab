# Verification and Testing

All tests are run in Cisco Packet Tracer (Desktop tab > Command Prompt or Web Browser on end devices; CLI tab on switches). Screenshots are saved in `screenshots/`.

Tip: the first ping across the network can lose 1-2 packets while ARP resolves. Run it again.

| # | Test | Source | Destination | Command | Expected result | Actual result | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | Wired client gets DHCP address | LABA-PC01 (Lab A, Bldg A) | - | `ipconfig` | IPv4 10.50.3.6-10.50.3.62, mask 255.255.255.192, gateway 10.50.3.1, DNS 10.50.4.72 | Pass (to be confirmed) | screenshots/test-01.png |
| 2 | Same-VLAN connectivity | LABA-PC01 | LABA-PC20 (CS VLAN 10) | `ping <LABA-PC20 IP>` | 4 replies | Pass (to be confirmed) | screenshots/test-02.png |
| 3 | Inter-VLAN routing in one building | LABA-PC01 (CS VLAN 10) | LABB-PC01 (Business VLAN 20) | `ping <LABB-PC01 IP>` | Replies (routed by BLDGA-DIST1 SVIs) | Pass (to be confirmed) | screenshots/test-03.png |
| 4 | Building A to Building B (OSPF) | LABA-PC01 (Bldg A) | LABC-PC01 (Engineering, Bldg B) | `ping <LABC-PC01 IP>` | Replies through CORE-SW1 | Pass (to be confirmed) | screenshots/test-04.png |
| 5 | Building B to Building C (OSPF) | LABC-PC01 (Bldg B) | C101-PC (Humanities, Bldg C) | `ping <C101-PC IP>` | Replies | Pass (to be confirmed) | screenshots/test-05.png |
| 6 | Wireless client (WPA2-PSK AES) gets an address | LAPTOP-A1 | its gateway | `ipconfig  then  ping <its gateway>` | Address in a WLAN subnet (e.g. 10.50.0.x) and replies from the gateway | Pass (to be confirmed) | screenshots/test-06.png |
| 7 | Outdoor wireless reaches the server room | LAPTOP-OUT1 | APP-SRV1 10.50.4.66 | `ping 10.50.4.66` | Replies | Pass (to be confirmed) | screenshots/test-07.png |
| 8 | DNS name resolution + file server | A210-WS (CS office) | files.campus.local (FILE-SRV1) | `ping files.campus.local` | Name resolves to 10.50.4.68 and replies | Pass (to be confirmed) | screenshots/test-08.png |
| 9 | Internal to Internet with NAT/PAT | LABA-PC01 | EXT-WEB1 192.0.2.20 | `ping 192.0.2.20  and Web Browser http://192.0.2.20` | Replies and the web page opens (source translated to 203.0.113.2 by CAMPUS-FW1) | Pass (to be confirmed) | screenshots/test-09.png |
| 10 | Internet reaches the public DMZ web server | INTERNET-HOST 192.0.2.10 | WEB-DMZ1 public 203.0.113.3 | `Web Browser http://203.0.113.3` | WEB-DMZ1 page opens (static NAT 203.0.113.3 -> 10.50.4.186, ACL allows TCP 80 only) | Pass (to be confirmed) | screenshots/test-10.png |
| 11 | IT Sandbox isolation (EXPECTED FAIL) | SANDBOX-PC1 | FILE-SRV1 10.50.4.68 and Admin gateway 10.50.4.33 | `ping 10.50.4.68  and  ping 10.50.4.33  (control: ping 10.50.4.113)` | **FAIL (by design):** Both FAIL (Destination host unreachable / timed out). Control ping to own gateway 10.50.4.113 works. | Pass (to be confirmed) | screenshots/test-11.png |
| 12 | Inbound Internet / DMZ cannot reach internal hosts (EXPECTED FAIL) | INTERNET-HOST, then WEB-DMZ1 | FILE-SRV1 10.50.4.68 | `ping 10.50.4.68 (from each)` | **FAIL (by design):** Both FAIL | Pass (to be confirmed) | screenshots/test-12.png |
| 13 | OSPF adjacencies and default route | CORE-SW1 CLI | - | `show ip ospf neighbor  and  show ip route` | 3 neighbors in FULL state (2.2.2.2, 3.3.3.3, 4.4.4.4); O routes for every building subnet; S* 0.0.0.0/0 via 10.50.4.194 | Pass (to be confirmed) | screenshots/test-13.png |
| 14 | VLANs and trunks | BLDGA-F1-SW1 CLI and BLDGA-DIST1 CLI | - | `show vlan brief  and  show interfaces trunk` | VLANs 10,101,104,991,999 present; Gi0/1 trunking, native VLAN 999 | Pass (to be confirmed) | screenshots/test-14.png |
| 15 | Management access limited to IT (SSH) | A225-WS (IT staff VLAN 40), then LABA-PC01 | CORE-SW1 10.50.4.129 | `ssh -l admin 10.50.4.129` | From A225-WS: password prompt, login works (password cisco123). From LABA-PC01: connection refused (ACL 10 on the VTY lines). | Pass (to be confirmed) | screenshots/test-15.png |

## Why the failed tests prove the network is correct

### Test 11 - IT Sandbox cannot reach servers or Administration

The IT Sandbox is where IT staff test new software and settings. Anything there may be broken or unsafe. ACL `SANDBOX-IN` is applied inbound on interface VLAN 50 of BLDGA-DIST1. It permits DHCP and traffic inside the sandbox subnet, **denies anything from 10.50.4.112/28 to 10.50.0.0/16**, and then permits the sandbox to reach the Internet. The switch answers with *Destination host unreachable* (administratively prohibited). The control ping to the sandbox's own gateway still works, which proves the PC is connected and the failure comes from the security policy, not a cabling mistake.

### Test 12 - The Internet and the DMZ cannot start connections to inside hosts

Internal addresses are private (RFC 1918) and are hidden behind PAT, so the Internet has no route to them. CAMPUS-FW1 also blocks unsolicited traffic from a lower security level to a higher one: outside (0) and dmz (50) cannot start sessions to inside (100). Only TCP 80 and ICMP to WEB-DMZ1 are permitted inbound by `OUTSIDE-IN`. If the public web server were ever compromised, the attacker still could not reach the file servers. That is the purpose of a DMZ.

## Test 01 - Wired client gets DHCP address

- Source: LABA-PC01 (Lab A, Bldg A)
- Destination: -
- Command: `ipconfig`
- Expected: IPv4 10.50.3.6-10.50.3.62, mask 255.255.255.192, gateway 10.50.3.1, DNS 10.50.4.72
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-01.png

## Test 02 - Same-VLAN connectivity

- Source: LABA-PC01
- Destination: LABA-PC20 (CS VLAN 10)
- Command: `ping <LABA-PC20 IP>`
- Expected: 4 replies
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-02.png

## Test 03 - Inter-VLAN routing in one building

- Source: LABA-PC01 (CS VLAN 10)
- Destination: LABB-PC01 (Business VLAN 20)
- Command: `ping <LABB-PC01 IP>`
- Expected: Replies (routed by BLDGA-DIST1 SVIs)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-03.png

## Test 04 - Building A to Building B (OSPF)

- Source: LABA-PC01 (Bldg A)
- Destination: LABC-PC01 (Engineering, Bldg B)
- Command: `ping <LABC-PC01 IP>`
- Expected: Replies through CORE-SW1
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-04.png

## Test 05 - Building B to Building C (OSPF)

- Source: LABC-PC01 (Bldg B)
- Destination: C101-PC (Humanities, Bldg C)
- Command: `ping <C101-PC IP>`
- Expected: Replies
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-05.png

## Test 06 - Wireless client (WPA2-PSK AES) gets an address

- Source: LAPTOP-A1
- Destination: its gateway
- Command: `ipconfig  then  ping <its gateway>`
- Expected: Address in a WLAN subnet (e.g. 10.50.0.x) and replies from the gateway
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-06.png

## Test 07 - Outdoor wireless reaches the server room

- Source: LAPTOP-OUT1
- Destination: APP-SRV1 10.50.4.66
- Command: `ping 10.50.4.66`
- Expected: Replies
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-07.png

## Test 08 - DNS name resolution + file server

- Source: A210-WS (CS office)
- Destination: files.campus.local (FILE-SRV1)
- Command: `ping files.campus.local`
- Expected: Name resolves to 10.50.4.68 and replies
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-08.png

## Test 09 - Internal to Internet with NAT/PAT

- Source: LABA-PC01
- Destination: EXT-WEB1 192.0.2.20
- Command: `ping 192.0.2.20  and Web Browser http://192.0.2.20`
- Expected: Replies and the web page opens (source translated to 203.0.113.2 by CAMPUS-FW1)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-09.png

## Test 10 - Internet reaches the public DMZ web server

- Source: INTERNET-HOST 192.0.2.10
- Destination: WEB-DMZ1 public 203.0.113.3
- Command: `Web Browser http://203.0.113.3`
- Expected: WEB-DMZ1 page opens (static NAT 203.0.113.3 -> 10.50.4.186, ACL allows TCP 80 only)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-10.png

## Test 11 - IT Sandbox isolation (EXPECTED FAIL)

- Source: SANDBOX-PC1
- Destination: FILE-SRV1 10.50.4.68 and Admin gateway 10.50.4.33
- Command: `ping 10.50.4.68  and  ping 10.50.4.33  (control: ping 10.50.4.113)`
- Expected: Both FAIL (Destination host unreachable / timed out). Control ping to own gateway 10.50.4.113 works. (failure is the correct behaviour)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-11.png

## Test 12 - Inbound Internet / DMZ cannot reach internal hosts (EXPECTED FAIL)

- Source: INTERNET-HOST, then WEB-DMZ1
- Destination: FILE-SRV1 10.50.4.68
- Command: `ping 10.50.4.68 (from each)`
- Expected: Both FAIL (failure is the correct behaviour)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-12.png

## Test 13 - OSPF adjacencies and default route

- Source: CORE-SW1 CLI
- Destination: -
- Command: `show ip ospf neighbor  and  show ip route`
- Expected: 3 neighbors in FULL state (2.2.2.2, 3.3.3.3, 4.4.4.4); O routes for every building subnet; S* 0.0.0.0/0 via 10.50.4.194
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-13.png

## Test 14 - VLANs and trunks

- Source: BLDGA-F1-SW1 CLI and BLDGA-DIST1 CLI
- Destination: -
- Command: `show vlan brief  and  show interfaces trunk`
- Expected: VLANs 10,101,104,991,999 present; Gi0/1 trunking, native VLAN 999
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-14.png

## Test 15 - Management access limited to IT (SSH)

- Source: A225-WS (IT staff VLAN 40), then LABA-PC01
- Destination: CORE-SW1 10.50.4.129
- Command: `ssh -l admin 10.50.4.129`
- Expected: From A225-WS: password prompt, login works (password cisco123). From LABA-PC01: connection refused (ACL 10 on the VTY lines).
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-15.png

