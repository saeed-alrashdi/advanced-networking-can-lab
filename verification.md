# Verification and Testing

All tests are run in Cisco Packet Tracer (Desktop tab > Command Prompt or Web Browser on end devices; CLI tab on switches). Screenshots are saved in `screenshots/`.

Tip: the first ping across the network can lose 1-2 packets while ARP resolves. Run it again.

| # | Test | Source | Destination | Command | Expected result | Actual result | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | Department workstation to local default gateway | A210-WS (Computer Science office, Bldg A, VLAN 10) | CS default gateway 10.50.3.1 | `ping 10.50.3.1` | 4 replies from 10.50.3.1 | Pass (to be confirmed) | screenshots/test-01.png |
| 2 | Department workstation to a permitted device in another building | A210-WS (Computer Science, Bldg A) | LABC-PC01 (Engineering lab, Bldg B) | `ping <LABC-PC01 IP>` | Replies (traffic crosses CORE-SW1 between buildings) | Pass (to be confirmed) | screenshots/test-02.png |
| 3 | Department workstation to a permitted campus server | A210-WS (Computer Science, Bldg A) | FILE-SRV1 10.50.4.68 (primary file server) | `ping 10.50.4.68` | Replies | Pass (to be confirmed) | screenshots/test-03.png |
| 4 | Wireless client to wireless gateway | LAPTOP-A1 (near Building A, SSID CAMPUS-WIFI) | its wireless default gateway (usually 10.50.0.1) | `ipconfig  then  ping <Default Gateway from ipconfig>` | IPv4 in a WLAN subnet (often 10.50.0.x). Replies from the gateway. | Pass (to be confirmed) | screenshots/test-04.png |
| 5 | Wireless client to a campus server | LAPTOP-A1 | APP-SRV1 10.50.4.66 | `ping 10.50.4.66` | Replies | Pass (to be confirmed) | screenshots/test-05.png |
| 6 | Wireless client to the simulated Internet | LAPTOP-A1 | EXT-WEB1 192.0.2.20 | `ping 192.0.2.20` | Replies (PAT on CAMPUS-FW1; ICMP inspection allows the return traffic) | Pass (to be confirmed) | screenshots/test-06.png |
| 7 | Administrative workstation to a permitted server-room device | A220-WS (Administration office, VLAN 30) | FILE-SRV1 10.50.4.68 | `ping 10.50.4.68` | Replies | Pass (to be confirmed) | screenshots/test-07.png |
| 8 | IT workstation to a permitted infrastructure device | A225-WS (IT staff office, VLAN 40) | CORE-SW1 management address 10.50.4.129 | `ssh -l admin 10.50.4.129` | Password prompt. Login works with lab password cisco123. Prompt shows CORE-SW1>. Type exit when done. | Pass (to be confirmed) | screenshots/test-08.png |
| 9 | Internal workstation to the Internet | LABA-PC01 (Lab A, Bldg A) | EXT-WEB1 192.0.2.20 | `ping 192.0.2.20  then Web Browser http://192.0.2.20` | Replies, and the web page opens (source translated to 203.0.113.2 by CAMPUS-FW1) | Pass (to be confirmed) | screenshots/test-09.png |
| 10 | External Internet host to the public DMZ web server | INTERNET-HOST 192.0.2.10 | WEB-DMZ1 public address 203.0.113.3 | `Web Browser http://203.0.113.3` | WEB-DMZ1 page opens (static NAT 203.0.113.3 -> 10.50.4.186, ACL allows TCP 80) | Pass (to be confirmed) | screenshots/test-10.png |
| 11 | External Internet host to an internal workstation (EXPECTED FAIL) | INTERNET-HOST 192.0.2.10 | LABA-PC01 (an internal department workstation) | `ping <LABA-PC01 IP>` | **FAIL (by design):** FAILS (Request timed out or Destination host unreachable). The workstation must not be reachable from the Internet. | Pass (to be confirmed) | screenshots/test-11.png |
| 12 | IT Sandbox to a prohibited administrative resource (EXPECTED FAIL) | SANDBOX-PC1 (IT Sandbox, VLAN 50) | Administration gateway 10.50.4.33 | `ping 10.50.4.33  (control: ping 10.50.4.113)` | **FAIL (by design):** Ping to 10.50.4.33 FAILS. Control ping to the sandbox's own gateway 10.50.4.113 works. | Pass (to be confirmed) | screenshots/test-12.png |
| 13 | Inter-building routing | LABA-PC01 (Bldg A), then CORE-SW1 CLI | LABC-PC01 (Bldg B) | `tracert <LABC-PC01 IP>  then, on CORE-SW1: show ip ospf neighbor` | tracert shows a path through Building A's gateway 10.50.3.1, then CORE-SW1, then Building B (for example 10.50.4.202), then LABC-PC01. CORE-SW1 has 3 OSPF neighbors in FULL state (router IDs 2.2.2.2, 3.3.3.3, 4.4.4.4). | Pass (to be confirmed) | screenshots/test-13.png |
| 14 | DHCP assignment | LABA-PC01 (Lab A, CS VLAN 10) | - | `ipconfig` | IPv4 in 10.50.3.6-10.50.3.62, mask 255.255.255.192, default gateway 10.50.3.1, DNS 10.50.4.72 | Pass (to be confirmed) | screenshots/test-14.png |
| 15 | DNS hostname resolution | A210-WS (Computer Science office) | files.campus.local (FILE-SRV1) | `ping files.campus.local` | The name resolves to 10.50.4.68 and the ping is answered | Pass (to be confirmed) | screenshots/test-15.png |

## Why the failed tests prove the network is correct

### Test 11 - An external Internet host cannot reach an internal workstation

LABA-PC01 uses a private address in 10.50.0.0/16 (RFC 1918). That address is never advertised to the simulated Internet: ISP-RTR1 only has a route to the campus public block 203.0.113.0/29. Internal users reach the Internet through PAT on CAMPUS-FW1, which hides their real addresses behind 203.0.113.2. CAMPUS-FW1 also blocks unsolicited traffic from a lower security level to a higher one: outside (0) cannot start a session to inside (100). ACL `OUTSIDE-IN` allows only HTTP (TCP 80) and ping to WEB-DMZ1 (10.50.4.186). There is no static NAT and no ACL entry for any workstation. So a ping from INTERNET-HOST (192.0.2.10) to LABA-PC01 must fail. That failure is the correct security behaviour. (Do not ping 203.0.113.3 for this test: that is the published web server, and it is supposed to answer.)

### Test 12 - The IT Sandbox cannot reach Administration

The IT Sandbox is where IT staff test new software and settings. Anything there may be broken or unsafe, so it must not reach administrative systems. ACL `SANDBOX-IN` is applied inbound on interface VLAN 50 of BLDGA-DIST1. It permits DHCP and traffic inside the sandbox subnet, **denies anything from 10.50.4.112/28 to 10.50.0.0/16** (which includes the Administration network 10.50.4.32/27), and then permits the sandbox to reach the Internet. The ping from SANDBOX-PC1 to the Administration gateway 10.50.4.33 therefore fails (Destination host unreachable or timed out). The control ping to the sandbox's own gateway 10.50.4.113 still works, which proves the PC is connected and the failure comes from the security policy, not a cabling mistake.

## Optional extra checks (not required by the assignment list)

These two checks support the design notes in the README. They are not part of the 15 required tests.

### Extra A - VLANs and trunks

- Source: BLDGA-F1-SW1 CLI (enable, password cisco123)
- Command: `show vlan brief` and `show interfaces trunk`
- Expected: VLANs 10, 101, 104, 991 and 999 are present; GigabitEthernet0/1 is trunking with native VLAN 999
- Screenshot (optional): screenshots/extra-vlans-trunks.png

### Extra B - SSH to CORE-SW1 is refused from a non-IT PC

- Source: LABA-PC01 (CS VLAN 10, not an IT or management address)
- Command: `ssh -l admin 10.50.4.129`
- Expected: connection refused (ACL 10 on the VTY lines allows only VLAN 40 and VLAN 990)
- This is the negative half of required test 8, which already shows that an IT workstation can log in.
- Screenshot (optional): screenshots/extra-ssh-denied.png

## Test 01 - Department workstation to local default gateway

- Source: A210-WS (Computer Science office, Bldg A, VLAN 10)
- Destination: CS default gateway 10.50.3.1
- Command: `ping 10.50.3.1`
- Expected: 4 replies from 10.50.3.1
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-01.png

## Test 02 - Department workstation to a permitted device in another building

- Source: A210-WS (Computer Science, Bldg A)
- Destination: LABC-PC01 (Engineering lab, Bldg B)
- Command: `ping <LABC-PC01 IP>`
- Expected: Replies (traffic crosses CORE-SW1 between buildings)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-02.png

## Test 03 - Department workstation to a permitted campus server

- Source: A210-WS (Computer Science, Bldg A)
- Destination: FILE-SRV1 10.50.4.68 (primary file server)
- Command: `ping 10.50.4.68`
- Expected: Replies
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-03.png

## Test 04 - Wireless client to wireless gateway

- Source: LAPTOP-A1 (near Building A, SSID CAMPUS-WIFI)
- Destination: its wireless default gateway (usually 10.50.0.1)
- Command: `ipconfig  then  ping <Default Gateway from ipconfig>`
- Expected: IPv4 in a WLAN subnet (often 10.50.0.x). Replies from the gateway.
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-04.png

## Test 05 - Wireless client to a campus server

- Source: LAPTOP-A1
- Destination: APP-SRV1 10.50.4.66
- Command: `ping 10.50.4.66`
- Expected: Replies
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-05.png

## Test 06 - Wireless client to the simulated Internet

- Source: LAPTOP-A1
- Destination: EXT-WEB1 192.0.2.20
- Command: `ping 192.0.2.20`
- Expected: Replies (PAT on CAMPUS-FW1; ICMP inspection allows the return traffic)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-06.png

## Test 07 - Administrative workstation to a permitted server-room device

- Source: A220-WS (Administration office, VLAN 30)
- Destination: FILE-SRV1 10.50.4.68
- Command: `ping 10.50.4.68`
- Expected: Replies
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-07.png

## Test 08 - IT workstation to a permitted infrastructure device

- Source: A225-WS (IT staff office, VLAN 40)
- Destination: CORE-SW1 management address 10.50.4.129
- Command: `ssh -l admin 10.50.4.129`
- Expected: Password prompt. Login works with lab password cisco123. Prompt shows CORE-SW1>. Type exit when done.
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-08.png

## Test 09 - Internal workstation to the Internet

- Source: LABA-PC01 (Lab A, Bldg A)
- Destination: EXT-WEB1 192.0.2.20
- Command: `ping 192.0.2.20  then Web Browser http://192.0.2.20`
- Expected: Replies, and the web page opens (source translated to 203.0.113.2 by CAMPUS-FW1)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-09.png

## Test 10 - External Internet host to the public DMZ web server

- Source: INTERNET-HOST 192.0.2.10
- Destination: WEB-DMZ1 public address 203.0.113.3
- Command: `Web Browser http://203.0.113.3`
- Expected: WEB-DMZ1 page opens (static NAT 203.0.113.3 -> 10.50.4.186, ACL allows TCP 80)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-10.png

## Test 11 - External Internet host to an internal workstation (EXPECTED FAIL)

- Source: INTERNET-HOST 192.0.2.10
- Destination: LABA-PC01 (an internal department workstation)
- Command: `ping <LABA-PC01 IP>`
- Expected: FAILS (Request timed out or Destination host unreachable). The workstation must not be reachable from the Internet. (failure is the correct behaviour)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-11.png

## Test 12 - IT Sandbox to a prohibited administrative resource (EXPECTED FAIL)

- Source: SANDBOX-PC1 (IT Sandbox, VLAN 50)
- Destination: Administration gateway 10.50.4.33
- Command: `ping 10.50.4.33  (control: ping 10.50.4.113)`
- Expected: Ping to 10.50.4.33 FAILS. Control ping to the sandbox's own gateway 10.50.4.113 works. (failure is the correct behaviour)
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-12.png

## Test 13 - Inter-building routing

- Source: LABA-PC01 (Bldg A), then CORE-SW1 CLI
- Destination: LABC-PC01 (Bldg B)
- Command: `tracert <LABC-PC01 IP>  then, on CORE-SW1: show ip ospf neighbor`
- Expected: tracert shows a path through Building A's gateway 10.50.3.1, then CORE-SW1, then Building B (for example 10.50.4.202), then LABC-PC01. CORE-SW1 has 3 OSPF neighbors in FULL state (router IDs 2.2.2.2, 3.3.3.3, 4.4.4.4).
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-13.png

## Test 14 - DHCP assignment

- Source: LABA-PC01 (Lab A, CS VLAN 10)
- Destination: -
- Command: `ipconfig`
- Expected: IPv4 in 10.50.3.6-10.50.3.62, mask 255.255.255.192, default gateway 10.50.3.1, DNS 10.50.4.72
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-14.png

## Test 15 - DNS hostname resolution

- Source: A210-WS (Computer Science office)
- Destination: files.campus.local (FILE-SRV1)
- Command: `ping files.campus.local`
- Expected: The name resolves to 10.50.4.68 and the ping is answered
- Actual result: Pass (to be confirmed)
- Screenshot: screenshots/test-15.png

