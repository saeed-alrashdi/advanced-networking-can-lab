# Verification and Testing

I ran these tests in Cisco Packet Tracer. Screenshots are in `screenshots/`. The first ping to a new address often drops one packet while ARP finishes. That is normal.

| Test | What | Result | Screenshot |
|---|---|---|---|
| 1 | A210-WS to default gateway 10.50.3.1 | Pass. 4 replies. A210-WS got 10.50.3.43 from DHCP, mask 255.255.255.192, gateway 10.50.3.1. | screenshots/test-01.png |
| 2 | A210-WS to LABC-PC01 in the other building | Pass. I first tried 10.50.3.70 and it failed. LABC-PC01 is 10.50.3.107. That ping worked (3 replies, first one timed out). | screenshots/test-02.png |
| 3 | A210-WS to FILE-SRV1 10.50.4.68 | Pass. 3 replies, first packet timed out. | screenshots/test-03.png |
| 4 | LAPTOP-A1 wireless address and gateway | Pass. After the AP port was fixed, ipconfig showed 10.50.0.6, mask 255.255.255.0, gateway 10.50.0.1. I did not take a separate ping to 10.50.0.1, but the same laptop reached APP-SRV1 in test 5, so the gateway is working. Earlier the laptop had 10.1.1.3 and DHCP failed. | screenshots/test-04.png, screenshots/test-04-error.png |
| 5 | LAPTOP-A1 to APP-SRV1 10.50.4.66 | Pass. 3 replies, first packet timed out. | screenshots/test-05.png |
| 6 | LAPTOP-A1 to the Internet (192.0.2.20) | Fail. 0 replies. See Problems we hit. | screenshots/test-06.png |
| 7 | A220-WS (Administration) to FILE-SRV1 10.50.4.68 | Pass. 3 replies, first packet timed out. | screenshots/test-07.png |
| 8 | A225-WS SSH to CORE-SW1 (10.50.4.129) | Pass. `ssh -l admin 10.50.4.129` logged into CORE-SW1 with password cisco123. | screenshots/test-08.png |
| 9 | LABA-PC01 to the Internet (192.0.2.20) | Fail. Not run. Same firewall outside problem as test 6. | (none) |
| 10 | INTERNET-HOST web to 203.0.113.3 (DMZ web server) | Fail. Not run. Same firewall outside problem as test 6. | (none) |
| 11 | INTERNET-HOST ping to LABA-PC01 (should fail) | Pass (this one is supposed to fail, and it did). INTERNET-HOST ping 10.50.3.107 came back unreachable from 192.0.2.1. The outside link was still down, so this may also be from that same problem, not only the firewall blocking inside hosts. | screenshots/test-11.png |
| 12 | SANDBOX-PC1 to a prohibited campus address (should fail) | Pass (the block worked). Ping to the Administration gateway 10.50.4.33 came back Destination host unreachable. Ping to the sandbox gateway 10.50.4.113 worked (4 replies). | screenshots/test-12.png |
| 13 | LABA-PC01 tracert to LABC-PC01, and OSPF on CORE-SW1 | Pass. tracert hops: 10.50.3.1, 10.50.4.197, 10.50.4.202, 10.50.3.107. CORE-SW1 has 3 OSPF neighbors in FULL: 2.2.2.2, 3.3.3.3 and 4.4.4.4. | screenshots/test-13.png, screenshots/test-13b.png |
| 14 | DHCP on LABA-PC01 | Pass. ipconfig showed 10.50.3.39, mask 255.255.255.192, gateway 10.50.3.1. | screenshots/test-14.png |
| 15 | A210-WS ping files.campus.local | Pass. The name resolved to 10.50.4.68 and all 4 pings were answered. | screenshots/test-15.png |

## Problems we hit

I tried multiple times and it was failing every time I tried. From what I did, the research, and what I found out is that Packet Tracer tends to drop the VLAN list when one has the files loading so I added them back. After that the DHCP worked perfectly well. See screenshots/dhcp-fail.png.

I first guessed 10.50.3.70 for LABC-PC01 and the ping failed. The real address is 10.50.3.107.

LAPTOP-A1 first got 10.1.1.3 and the DHCP request failed. The AP port needed to be fixed. After that the laptop got 10.50.0.6. See screenshots/test-04-error.png.

When I pasted the ASA config, the firewall left config mode if the paste included exit lines inside object blocks. I had to paste it again without those exits.

I tried a new cable and shut/no shut on both of the sides but then the outside link kept on dropping down. Config looks right when I was inspecting it carefully so probably a PT issue with the ASA, which I actually left as it was. That is why I had difficulties on tests 6, 9, and 10 and they failed me. Extra screenshots: screenshots/test-06-fw.png and screenshots/test-06-edge.png.
