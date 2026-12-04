# GUI settings for Packet Tracer end devices (no CLI on these)

These devices have no CLI, so the settings go in the GUI. All servers: click the server > Desktop tab > IP Configuration > Static.

| Device | IPv4 address | Subnet mask | Default gateway | DNS server | Services (Services tab) |
|---|---|---|---|---|---|
| APP-SRV1 | 10.50.4.66 | 255.255.255.224 | 10.50.4.65 | 10.50.4.72 | HTTP on (application portal) |
| APP-SRV2 | 10.50.4.67 | 255.255.255.224 | 10.50.4.65 | 10.50.4.72 | HTTP on (application portal 2) |
| FILE-SRV1 | 10.50.4.68 | 255.255.255.224 | 10.50.4.65 | 10.50.4.72 | FTP on (primary file share) |
| FILE-BAK1 | 10.50.4.69 | 255.255.255.224 | 10.50.4.65 | 10.50.4.72 | FTP on (backup copy) |
| PRINT-SRV1 | 10.50.4.70 | 255.255.255.224 | 10.50.4.65 | 10.50.4.72 | leave defaults (print server role, labeled) |
| NAS1 | 10.50.4.71 | 255.255.255.224 | 10.50.4.65 | 10.50.4.72 | FTP on (storage, labeled NAS) |
| DNS-SRV1 | 10.50.4.72 | 255.255.255.224 | 10.50.4.65 | 10.50.4.72 | DNS on, add records below |
| IDS-IPS1 | 10.50.4.73 | 255.255.255.224 | 10.50.4.65 | 10.50.4.72 | turn HTTP/HTTPS off (sensor only) |
| KMS-ADMIN1 (PC) | 10.50.4.135 | 255.255.255.240 | 10.50.4.129 | 10.50.4.72 | n/a (admin console) |
| WEB-DMZ1 | 10.50.4.186 | 255.255.255.248 | 10.50.4.185 | 10.50.4.72 | HTTP on (public web site) |
| PROXY-DMZ1 | 10.50.4.187 | 255.255.255.248 | 10.50.4.185 | 10.50.4.72 | HTTP off (proxy role, labeled) |
| INTERNET-HOST (PC) | 192.0.2.10 | 255.255.255.0 | 192.0.2.1 | (blank) | n/a |
| EXT-WEB1 | 192.0.2.20 | 255.255.255.0 | 192.0.2.1 | (blank) | HTTP on (an Internet web site) |

## DNS-SRV1 records (Services tab > DNS > DNS Service On)

| Name | Type | Address |
|---|---|---|
| web.campus.local | A Record | 10.50.4.186 |
| files.campus.local | A Record | 10.50.4.68 |
| app.campus.local | A Record | 10.50.4.66 |
| backup.campus.local | A Record | 10.50.4.69 |

## Wireless access points (AccessPoint-PT)

Click the AP > Config tab > Port 1 (the wireless port):

- SSID: `CAMPUS-WIFI`
- Authentication: WPA2-PSK
- PSK Pass Phrase: `CampusLab2026` (lab-only placeholder)
- Encryption Type: AES

| AP | Building / floor | Switch port | VLAN | Channel |
|---|---|---|---|---|
| AP-A-F1-01 | Building A floor 1 | BLDGA-F1-SW1 Fa0/23 | 101 WLAN-A | 1 |
| AP-OUTDOOR-01 | outdoor common area | BLDGA-F1-SW1 Fa0/24 | 104 WLAN-OUT | 6 |
| AP-A-F2-01 | Building A floor 2 | BLDGA-F2-SW1 Fa0/23 | 101 WLAN-A | 6 |
| AP-B-F1-01 | Building B floor 1 | BLDGB-F1-SW1 Fa0/23 | 102 WLAN-B | 11 |
| AP-B-F2-01 | Building B floor 2 | BLDGB-F2-SW1 Fa0/23 | 102 WLAN-B | 1 |
| AP-C-F1-01 | Building C floor 1 | BLDGC-F1-SW1 Fa0/23 | 103 WLAN-C | 6 |
| AP-C-F2-01 | Building C floor 2 | BLDGC-F2-SW1 Fa0/23 | 103 WLAN-C | 11 |

## Laptops (Laptop-PT with WPC300N wireless card)

Config tab > Wireless0: SSID `CAMPUS-WIFI`, WPA2-PSK, pass phrase `CampusLab2026`, Encryption AES, IP Configuration = DHCP.

| Laptop | Place it near | Expected subnet |
|---|---|---|
| LAPTOP-A1 | Building A | 10.50.0.0/24 (WLAN-A) |
| LAPTOP-B1 | Building B | 10.50.1.0/24 (WLAN-B) |
| LAPTOP-C1 | Building C | 10.50.2.0/25 (WLAN-C) |
| LAPTOP-OUT1 | Outdoor area | 10.50.2.128/25 (WLAN-OUT) |

Same SSID everywhere, so a laptop may join any nearby AP (roaming). Any WLAN subnet address is a pass.

## Wired PCs and printers

Every lab PC, lecture PC, office workstation and network printer uses **DHCP** (Desktop > IP Configuration > DHCP; printers: Config tab > FastEthernet0 > DHCP).
The distribution switch for that building hands out the address, gateway and DNS server.

## Labeled-only items (Packet Tracer has no device for these)

- UPS1: rack UPS in the server room. Shown as a text note inside the server-room box.
- IDS-IPS1: Packet Tracer has no stand-alone IDS appliance. A Server-PT named IDS-IPS1 represents the hardware sensor on the server segment; the ASA firewall provides the enforcement point.
- PROXY-DMZ1: Packet Tracer servers have no proxy service. A Server-PT named PROXY-DMZ1 represents the forward proxy in the DMZ.
- PRINT-SRV1 and NAS1: Server-PT devices named for their role.
- KMS-ADMIN1: a PC on the management VLAN that represents the keyboard/monitor admin console in the rack.
