# Verification and Testing

Tests were run in Cisco Packet Tracer. Screenshots are in `screenshots/`. The first ping to a new address often drops one packet while ARP finishes. That is normal.

| Test | What | Result | Screenshot |
|---|---|---|---|
| 1 | A210-WS to default gateway 10.50.3.1 | Pass. 4 replies. A210-WS got 10.50.3.43 from DHCP, mask 255.255.255.192, gateway 10.50.3.1. | screenshots/test-01.png |
| 2 | A210-WS to LABC-PC01 in the other building | Pass. I first tried 10.50.3.70 and it failed. LABC-PC01 is 10.50.3.107. That ping worked (3 replies, first one timed out). | screenshots/test-02.png |
| 3 | A210-WS to FILE-SRV1 10.50.4.68 | Pass. 3 replies, first packet timed out. | screenshots/test-03.png |
| 4 | LAPTOP-A1 wireless address and gateway | Pass. After the AP port was fixed, ipconfig showed 10.50.0.6, mask 255.255.255.0, gateway 10.50.0.1. I did not take a separate ping to 10.50.0.1, but the same laptop reached APP-SRV1 in test 5, so the gateway is working. Earlier the laptop had 10.1.1.3 and DHCP failed. | screenshots/test-04.png, screenshots/test-04-error.png |
| 5 | LAPTOP-A1 to APP-SRV1 10.50.4.66 | Pass. 3 replies, first packet timed out. | screenshots/test-05.png |
| 6 | LAPTOP-A1 to the Internet (192.0.2.20) | Fail. 0 replies. See Problems we hit. | screenshots/test-06.png |
| 7 | A220-WS (Administration) to a permitted device | Pass. Pinged LABC-PC01 10.50.3.107, 4 replies. I used that address instead of FILE-SRV1 10.50.4.68. FILE-SRV1 already answered from A210-WS in tests 3 and 15. | screenshots/test-07.png |
| 8 | A225-WS SSH to an infrastructure device | Pass. `ssh -l admin 10.50.0.1` logged into BLDGA-DIST1 with password cisco123. I then typed the same ssh command again from the switch prompt and got Connection refused. That happened because I was already on the switch. | screenshots/test-08.png |
| 9 | LABA-PC01 to the Internet (192.0.2.20) | Fail. Not run. Same firewall outside problem as test 6. | (none) |
| 10 | INTERNET-HOST web to 203.0.113.3 (DMZ web server) | Fail. Not run. Same firewall outside problem as test 6. | (none) |
| 11 | INTERNET-HOST ping to LABA-PC01 (should fail) | Not tested. This one is supposed to fail. I skipped it because the outside link was down. | (none) |
| 12 | SANDBOX-PC1 to a prohibited campus address (should fail) | Pass (the block worked). Ping to 10.50.3.107 came back Destination host unreachable from 10.50.4.113 (the sandbox gateway). I pinged LABC-PC01, not the Administration gateway 10.50.4.33, but the sandbox ACL blocks all of 10.50.0.0/16 so this still shows the sandbox is isolated. | screenshots/test-12.png |
| 13 | LABA-PC01 tracert to LABC-PC01, and OSPF on CORE-SW1 | Pass. tracert hops: 10.50.3.1, 10.50.4.197, 10.50.4.202, 10.50.3.107. CORE-SW1 has 3 OSPF neighbors in FULL: 2.2.2.2, 3.3.3.3 and 4.4.4.4. | screenshots/test-13.png, screenshots/test-13b.png |
| 14 | DHCP on LABA-PC01 | No ipconfig screenshot from LABA-PC01 itself. On the same CS VLAN, A210-WS got 10.50.3.43, mask 255.255.255.192, gateway 10.50.3.1 from DHCP. LABC-PC01 in the other building also got a DHCP address (10.50.3.107). | screenshots/test-01.png (A210-WS ipconfig) |
| 15 | A210-WS ping files.campus.local | Pass. The name resolved to 10.50.4.68 and all 4 pings were answered. | screenshots/test-15.png |

## Problems we hit

VLANs were missing after Packet Tracer loaded the file, so A210-WS first got a 169.254 address and no gateway. After the VLAN list was put back on the switches, DHCP worked. See screenshots/dhcp-fail.png.

I first guessed 10.50.3.70 for LABC-PC01 and the ping failed. The real address is 10.50.3.107.

LAPTOP-A1 first got 10.1.1.3 and the DHCP request failed. The AP port needed to be fixed. After that the laptop got 10.50.0.6. See screenshots/test-04-error.png.

When pasting the ASA config, the firewall left config mode if the paste included exit lines inside object blocks. The config had to be pasted without those exits.

Tests 6, 9 and 10 failed because the firewall outside link (CAMPUS-FW1 GigabitEthernet1/1 to EDGE-RTR1 GigabitEthernet0/0) keeps going line protocol down in Packet Tracer. I checked the config: nameif outside, address 203.0.113.2/29, and route outside 0.0.0.0 0.0.0.0 203.0.113.1. I put in a new copper straight-through cable and did shutdown / no shutdown on both sides. EDGE-RTR1 can ping the ISP (198.51.100.1) fine, and the firewall can ping the core (10.50.4.193). The outside ping to 203.0.113.1 still fails. I left this as a known issue. Extra screenshots: screenshots/test-06-fw.png and screenshots/test-06-edge.png.
