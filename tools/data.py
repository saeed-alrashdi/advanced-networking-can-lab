"""Single source of truth for the CAN design. Everything else is generated from here."""
import ipaddress as ip

SSID = "CAMPUS-WIFI"
WIFI_KEY = "CampusLab2026"      # lab-only placeholder
LAB_PASS = "cisco123"           # lab-only placeholder
DOMAIN = "campus.local"
DNS_IP = "10.50.4.72"

# name, vlan, purpose, building, cidr, hosts_now, growth_note, dhcp(bool)
SUBNETS = [
    # vlan, name, purpose, where, network, planned_hosts, growth_pct, dhcp
    (101, "WLAN-A",      "Wireless users, Building A (SSID CAMPUS-WIFI)",      "Bldg A",   "10.50.0.0/24",   120, 50, True),
    (102, "WLAN-B",      "Wireless users, Building B (SSID CAMPUS-WIFI)",      "Bldg B",   "10.50.1.0/24",   100, 50, True),
    (103, "WLAN-C",      "Wireless users, Building C (SSID CAMPUS-WIFI)",      "Bldg C",   "10.50.2.0/25",   70,  50, True),
    (104, "WLAN-OUT",    "Wireless users, outdoor common area",                 "Outdoor",  "10.50.2.128/25", 60,  50, True),
    (10,  "CS",          "Computer Science department (Lab A, rooms, offices)", "Bldg A",   "10.50.3.0/26",   35,  50, True),
    (60,  "ENGINEERING", "Engineering department (Lab C, rooms, offices)",     "Bldg B",   "10.50.3.64/26",  34,  50, True),
    (20,  "BUSINESS",    "Business department (Lab B, rooms, offices)",        "Bldg A",   "10.50.3.128/26", 25,  50, True),
    (70,  "MATH-SCI",    "Mathematics and Science department",                 "Bldg B",   "10.50.3.192/27", 18,  50, True),
    (80,  "HUMANITIES",  "Humanities department",                              "Bldg C",   "10.50.3.224/27", 16,  50, True),
    (90,  "ARTS-COMM",   "Arts and Communication department",                  "Bldg C",   "10.50.4.0/27",   14,  50, True),
    (30,  "ADMIN",       "Administration offices",                             "Bldg A",   "10.50.4.32/27",  10,  50, True),
    (200, "SERVERS",     "Server room: app, file, backup, print, NAS, DNS, IDS","Bldg A server room", "10.50.4.64/27", 8, 100, False),
    (40,  "IT-STAFF",    "IT department staff workstations and printers",      "Bldg A",   "10.50.4.96/28",  6,  50, True),
    (50,  "IT-SANDBOX",  "IT Sandbox (isolated test network)",                 "Bldg A",   "10.50.4.112/28", 2,  300, True),
    (990, "MGMT-CORE",   "Management: server-room switch + KMS admin console", "Bldg A server room", "10.50.4.128/28", 2, 300, False),
    (991, "MGMT-A",      "Management: Building A access switches",             "Bldg A",   "10.50.4.144/28", 4,  50, False),
    (992, "MGMT-B",      "Management: Building B access switches",             "Bldg B",   "10.50.4.160/28", 3,  100, False),
    (993, "MGMT-C",      "Management: Building C access switches",             "Bldg C",   "10.50.4.176/29", 2,  50, False),
    (None,"DMZ",         "DMZ: WEB-DMZ1 and PROXY-DMZ1 (ASA dmz interface)",   "Bldg A server room", "10.50.4.184/29", 2, 50, False),
    (None,"P2P-FW-CORE", "Routed link CAMPUS-FW1 inside <-> CORE-SW1",         "Infrastructure", "10.50.4.192/30", 2, 0, False),
    (None,"P2P-CORE-A",  "Routed link CORE-SW1 <-> BLDGA-DIST1",               "Infrastructure", "10.50.4.196/30", 2, 0, False),
    (None,"P2P-CORE-B",  "Routed link CORE-SW1 <-> BLDGB-DIST1 (fiber in real campus)", "Infrastructure", "10.50.4.200/30", 2, 0, False),
    (None,"P2P-CORE-C",  "Routed link CORE-SW1 <-> BLDGC-DIST1 (fiber in real campus)", "Infrastructure", "10.50.4.204/30", 2, 0, False),
]

# Outside / simulated Internet (documentation ranges, not part of 10.50.0.0/16)
OUTSIDE = [
    ("OUTSIDE-EDGE", "CAMPUS-FW1 outside <-> EDGE-RTR1 (public block, .3 = WEB-DMZ1 static NAT)", "203.0.113.0/29"),
    ("EDGE-ISP",     "EDGE-RTR1 <-> ISP-RTR1",                                                  "198.51.100.0/30"),
    ("INTERNET-LAN", "Simulated Internet: INTERNET-HOST and EXT-WEB1",                          "192.0.2.0/24"),
]

VLAN_NAMES = {s[0]: s[1] for s in SUBNETS if s[0]}
VLAN_NAMES[999] = "NATIVE-UNUSED"

def net(name):
    for s in SUBNETS:
        if s[1] == name:
            return ip.ip_network(s[4])
    for o in OUTSIDE:
        if o[0] == name:
            return ip.ip_network(o[2])
    raise KeyError(name)

def gw(name):
    return str(next(net(name).hosts()))

def by_vlan(v):
    for s in SUBNETS:
        if s[0] == v:
            return s
    raise KeyError(v)

def mask(name):
    return str(net(name).netmask)

def wild(name):
    return str(net(name).hostmask)

# Static addresses: device -> (ip, network name, gateway)
STATIC = {
    # p2p
    "CORE-SW1 Gi1/0/1":      ("10.50.4.193", "P2P-FW-CORE"),
    "CAMPUS-FW1 inside G1/2":("10.50.4.194", "P2P-FW-CORE"),
    "CORE-SW1 Gi1/0/2":      ("10.50.4.197", "P2P-CORE-A"),
    "BLDGA-DIST1 Gi0/1":     ("10.50.4.198", "P2P-CORE-A"),
    "CORE-SW1 Gi1/0/3":      ("10.50.4.201", "P2P-CORE-B"),
    "BLDGB-DIST1 Gi0/1":     ("10.50.4.202", "P2P-CORE-B"),
    "CORE-SW1 Gi1/0/4":      ("10.50.4.205", "P2P-CORE-C"),
    "BLDGC-DIST1 Gi0/1":     ("10.50.4.206", "P2P-CORE-C"),
    # servers
    "APP-SRV1":   ("10.50.4.66", "SERVERS"),
    "APP-SRV2":   ("10.50.4.67", "SERVERS"),
    "FILE-SRV1":  ("10.50.4.68", "SERVERS"),
    "FILE-BAK1":  ("10.50.4.69", "SERVERS"),
    "PRINT-SRV1": ("10.50.4.70", "SERVERS"),
    "NAS1":       ("10.50.4.71", "SERVERS"),
    "DNS-SRV1":   ("10.50.4.72", "SERVERS"),
    "IDS-IPS1":   ("10.50.4.73", "SERVERS"),
    # mgmt
    "SRV-SW1 (VLAN 990)":     ("10.50.4.130", "MGMT-CORE"),
    "KMS-ADMIN1":             ("10.50.4.135", "MGMT-CORE"),
    "BLDGA-F1-SW1 (VLAN 991)":("10.50.4.146", "MGMT-A"),
    "BLDGA-F1-SW2 (VLAN 991)":("10.50.4.147", "MGMT-A"),
    "BLDGA-F2-SW1 (VLAN 991)":("10.50.4.148", "MGMT-A"),
    "BLDGA-F2-SW2 (VLAN 991)":("10.50.4.149", "MGMT-A"),
    "BLDGB-F1-SW1 (VLAN 992)":("10.50.4.162", "MGMT-B"),
    "BLDGB-F2-SW1 (VLAN 992)":("10.50.4.163", "MGMT-B"),
    "BLDGB-F2-SW2 (VLAN 992)":("10.50.4.164", "MGMT-B"),
    "BLDGC-F1-SW1 (VLAN 993)":("10.50.4.178", "MGMT-C"),
    "BLDGC-F2-SW1 (VLAN 993)":("10.50.4.179", "MGMT-C"),
    # dmz
    "CAMPUS-FW1 dmz G1/3": ("10.50.4.185", "DMZ"),
    "WEB-DMZ1":            ("10.50.4.186", "DMZ"),
    "PROXY-DMZ1":          ("10.50.4.187", "DMZ"),
    # outside
    "EDGE-RTR1 G0/0":          ("203.0.113.1", "OUTSIDE-EDGE"),
    "CAMPUS-FW1 outside G1/1": ("203.0.113.2", "OUTSIDE-EDGE"),
    "WEB-DMZ1 public (static NAT)": ("203.0.113.3", "OUTSIDE-EDGE"),
    "ISP-RTR1 G0/0":           ("198.51.100.1", "EDGE-ISP"),
    "EDGE-RTR1 G0/1":          ("198.51.100.2", "EDGE-ISP"),
    "ISP-RTR1 G0/1":           ("192.0.2.1", "INTERNET-LAN"),
    "INTERNET-HOST":           ("192.0.2.10", "INTERNET-LAN"),
    "EXT-WEB1":                ("192.0.2.20", "INTERNET-LAN"),
}

# Gateways for statically addressed end hosts
HOST_GW = {
    "SERVERS": gw("SERVERS"), "MGMT-CORE": gw("MGMT-CORE"), "DMZ": "10.50.4.185",
    "INTERNET-LAN": "192.0.2.1",
}

DHCP_EXCLUDE = 5   # first 5 usable addresses kept for gateway / static use

# Which distribution/core device is the gateway for each VLAN
GATEWAY_DEVICE = {
    10: "BLDGA-DIST1", 20: "BLDGA-DIST1", 30: "BLDGA-DIST1", 40: "BLDGA-DIST1", 50: "BLDGA-DIST1",
    101: "BLDGA-DIST1", 104: "BLDGA-DIST1", 991: "BLDGA-DIST1",
    60: "BLDGB-DIST1", 70: "BLDGB-DIST1", 102: "BLDGB-DIST1", 992: "BLDGB-DIST1",
    80: "BLDGC-DIST1", 90: "BLDGC-DIST1", 103: "BLDGC-DIST1", 993: "BLDGC-DIST1",
    200: "CORE-SW1", 990: "CORE-SW1",
}

# ---------------- Access switch port plans ----------------
# Each entry: (port_range_list, vlan, description, [device names])
def pcs(prefix, n, start=1):
    return [f"{prefix}{i:02d}" for i in range(start, start + n)]

def offices(rooms, dept):
    """returns list of (pc, printer) names for office rooms"""
    out = []
    for r in rooms:
        out.append((f"{r}-WS", f"{r}-PRN"))
    return out

def office_ports(first_port, rooms):
    rows = []
    p = first_port
    for r in rooms:
        rows.append((p, f"{r}-WS", f"Office {r} workstation"))
        rows.append((p + 1, f"{r}-PRN", f"Office {r} network printer"))
        p += 2
    return rows

ACCESS = {}

def build_access():
    A = {}
    # BLDGA-F1-SW1: Lab A
    rows = []
    for i, n in enumerate(pcs("LABA-PC", 20), start=1):
        rows.append((i, n, "Lab A (room A101) computer", 10))
    rows.append((23, "AP-A-F1-01", "Wireless AP, Building A floor 1", 101))
    rows.append((24, "AP-OUTDOOR-01", "Wireless AP, outdoor common area", 104))
    A["BLDGA-F1-SW1"] = dict(bldg="A", floor=1, uplink=("Gi0/1", "BLDGA-DIST1", "Fa0/1"), mgmt=991, ports=rows)
    rows = []
    for i, n in enumerate(pcs("LABB-PC", 10), start=1):
        rows.append((i, n, "Lab B (room A102) computer", 20))
    rows += [(11, "A103-PC", "Classroom A103 lecture PC (CS)", 10), (12, "A104-PC", "Classroom A104 lecture PC (CS)", 10),
             (13, "A105-PC", "Classroom A105 lecture PC (Business)", 20), (14, "A106-PC", "Classroom A106 lecture PC (Business)", 20),
             (15, "SANDBOX-PC1", "IT Sandbox test bench", 50), (16, "SANDBOX-PC2", "IT Sandbox test bench", 50)]
    A["BLDGA-F1-SW2"] = dict(bldg="A", floor=1, uplink=("Gi0/1", "BLDGA-DIST1", "Fa0/2"), mgmt=991, ports=rows)
    rows = [(p, n, d, 10) for p, n, d in office_ports(1, [f"A{r}" for r in range(210, 215)])]
    rows += [(p, n, d, 20) for p, n, d in office_ports(11, [f"A{r}" for r in range(215, 220)])]
    rows.append((23, "AP-A-F2-01", "Wireless AP, Building A floor 2", 101))
    A["BLDGA-F2-SW1"] = dict(bldg="A", floor=2, uplink=("Gi0/1", "BLDGA-DIST1", "Fa0/3"), mgmt=991, ports=rows)
    rows = [(p, n, d, 30) for p, n, d in office_ports(1, [f"A{r}" for r in range(220, 225)])]
    rows += [(p, n, d, 40) for p, n, d in office_ports(11, [f"A{r}" for r in range(225, 228)])]
    rows += [(17, "A201-PC", "Classroom A201 lecture PC (CS)", 10), (18, "A202-PC", "Classroom A202 lecture PC (CS)", 10),
             (19, "A203-PC", "Classroom A203 lecture PC (CS)", 10), (20, "A204-PC", "Classroom A204 lecture PC (Business)", 20),
             (21, "A205-PC", "Classroom A205 lecture PC (Business)", 20), (22, "A206-PC", "Classroom A206 lecture PC (Business)", 20)]
    A["BLDGA-F2-SW2"] = dict(bldg="A", floor=2, uplink=("Gi0/1", "BLDGA-DIST1", "Fa0/4"), mgmt=991, ports=rows)
    # Building B
    rows = [(i, n, "Lab C (room B101) computer", 60) for i, n in enumerate(pcs("LABC-PC", 15), start=1)]
    rows += [(16, "B102-PC", "Classroom B102 lecture PC (Engineering)", 60), (17, "B103-PC", "Classroom B103 lecture PC (Engineering)", 60),
             (18, "B104-PC", "Classroom B104 lecture PC (Math/Science)", 70), (19, "B105-PC", "Classroom B105 lecture PC (Math/Science)", 70),
             (23, "AP-B-F1-01", "Wireless AP, Building B floor 1", 102)]
    A["BLDGB-F1-SW1"] = dict(bldg="B", floor=1, uplink=("Gi0/1", "BLDGB-DIST1", "Fa0/1"), mgmt=992, ports=rows)
    rows = [(p, n, d, 60) for p, n, d in office_ports(1, [f"B{r}" for r in range(210, 217)])]
    rows += [(15, "B201-PC", "Classroom B201 lecture PC (Engineering)", 60), (16, "B202-PC", "Classroom B202 lecture PC (Engineering)", 60),
             (17, "B203-PC", "Classroom B203 lecture PC (Engineering)", 60), (23, "AP-B-F2-01", "Wireless AP, Building B floor 2", 102)]
    A["BLDGB-F2-SW1"] = dict(bldg="B", floor=2, uplink=("Gi0/1", "BLDGB-DIST1", "Fa0/2"), mgmt=992, ports=rows)
    rows = [(p, n, d, 70) for p, n, d in office_ports(1, [f"B{r}" for r in range(217, 224)])]
    rows += [(15, "B204-PC", "Classroom B204 lecture PC (Math/Science)", 70), (16, "B205-PC", "Classroom B205 lecture PC (Math/Science)", 70)]
    A["BLDGB-F2-SW2"] = dict(bldg="B", floor=2, uplink=("Gi0/1", "BLDGB-DIST1", "Fa0/3"), mgmt=992, ports=rows)
    # Building C
    rows = [(p, n, d, 80) for p, n, d in office_ports(1, [f"C{r}" for r in range(110, 116)])]
    rows += [(13, "C101-PC", "Classroom C101 lecture PC (Humanities)", 80), (14, "C102-PC", "Classroom C102 lecture PC (Humanities)", 80),
             (15, "C103-PC", "Classroom C103 lecture PC (Arts/Comm)", 90), (16, "C104-PC", "Classroom C104 lecture PC (Arts/Comm)", 90),
             (23, "AP-C-F1-01", "Wireless AP, Building C floor 1", 103)]
    A["BLDGC-F1-SW1"] = dict(bldg="C", floor=1, uplink=("Gi0/1", "BLDGC-DIST1", "Fa0/1"), mgmt=993, ports=rows)
    rows = [(p, n, d, 90) for p, n, d in office_ports(1, [f"C{r}" for r in range(210, 215)])]
    rows += [(11, "C201-PC", "Classroom C201 lecture PC (Humanities)", 80), (12, "C202-PC", "Classroom C202 lecture PC (Humanities)", 80),
             (13, "C203-PC", "Classroom C203 lecture PC (Arts/Comm)", 90), (14, "C204-PC", "Classroom C204 lecture PC (Arts/Comm)", 90),
             (23, "AP-C-F2-01", "Wireless AP, Building C floor 2", 103)]
    A["BLDGC-F2-SW1"] = dict(bldg="C", floor=2, uplink=("Gi0/1", "BLDGC-DIST1", "Fa0/2"), mgmt=993, ports=rows)
    return A

ACCESS = build_access()

MGMT_IP = {
    "BLDGA-F1-SW1": "10.50.4.146", "BLDGA-F1-SW2": "10.50.4.147", "BLDGA-F2-SW1": "10.50.4.148", "BLDGA-F2-SW2": "10.50.4.149",
    "BLDGB-F1-SW1": "10.50.4.162", "BLDGB-F2-SW1": "10.50.4.163", "BLDGB-F2-SW2": "10.50.4.164",
    "BLDGC-F1-SW1": "10.50.4.178", "BLDGC-F2-SW1": "10.50.4.179",
}
MGMT_NET = {991: "MGMT-A", 992: "MGMT-B", 993: "MGMT-C"}

SERVER_PORTS = [
    (1, "APP-SRV1", "Application server 1"), (2, "APP-SRV2", "Application server 2"),
    (3, "FILE-SRV1", "Primary file server"), (4, "FILE-BAK1", "Backup file server"),
    (5, "PRINT-SRV1", "Print server"), (6, "NAS1", "Network attached storage"),
    (7, "DNS-SRV1", "DNS server (campus.local)"), (8, "IDS-IPS1", "Hardware IDS/IPS sensor (represented)"),
]
KMS_PORT = 20

# Infrastructure cabling: (devA, portA, devB, portB, cable, note)
CABLES = [
    ("CAMPUS-FW1", "GigabitEthernet1/1", "EDGE-RTR1", "GigabitEthernet0/0", "Copper Cross-Over", "outside"),
    ("CAMPUS-FW1", "GigabitEthernet1/2", "CORE-SW1", "GigabitEthernet1/0/1", "Copper Straight-Through", "inside"),
    ("CAMPUS-FW1", "GigabitEthernet1/3", "DMZ-SW1", "GigabitEthernet0/1", "Copper Straight-Through", "dmz"),
    ("EDGE-RTR1", "GigabitEthernet0/1", "ISP-RTR1", "GigabitEthernet0/0", "Copper Cross-Over", "Internet uplink"),
    ("ISP-RTR1", "GigabitEthernet0/1", "ISP-SW1", "GigabitEthernet0/1", "Copper Straight-Through", "simulated Internet LAN"),
    ("ISP-SW1", "FastEthernet0/1", "INTERNET-HOST", "FastEthernet0", "Copper Straight-Through", ""),
    ("ISP-SW1", "FastEthernet0/2", "EXT-WEB1", "FastEthernet0", "Copper Straight-Through", ""),
    ("CORE-SW1", "GigabitEthernet1/0/2", "BLDGA-DIST1", "GigabitEthernet0/1", "Copper Cross-Over", "backbone to Building A"),
    ("CORE-SW1", "GigabitEthernet1/0/3", "BLDGB-DIST1", "GigabitEthernet0/1", "Copper Cross-Over", "backbone to Building B (fiber in real life)"),
    ("CORE-SW1", "GigabitEthernet1/0/4", "BLDGC-DIST1", "GigabitEthernet0/1", "Copper Cross-Over", "backbone to Building C (fiber in real life)"),
    ("CORE-SW1", "GigabitEthernet1/0/5", "SRV-SW1", "GigabitEthernet0/1", "Copper Cross-Over", "server room trunk"),
    ("DMZ-SW1", "FastEthernet0/1", "WEB-DMZ1", "FastEthernet0", "Copper Straight-Through", ""),
    ("DMZ-SW1", "FastEthernet0/2", "PROXY-DMZ1", "FastEthernet0", "Copper Straight-Through", ""),
]
for sw, d in ACCESS.items():
    lp, dist, dp = d["uplink"]
    CABLES.append((dist, dp.replace("Fa", "FastEthernet"), sw, lp.replace("Gi", "GigabitEthernet"), "Copper Cross-Over", f"uplink floor {d['floor']}"))
for p, n, d in SERVER_PORTS:
    CABLES.append(("SRV-SW1", f"FastEthernet0/{p}", n, "FastEthernet0", "Copper Straight-Through", d))
CABLES.append(("SRV-SW1", f"FastEthernet0/{KMS_PORT}", "KMS-ADMIN1", "FastEthernet0", "Copper Straight-Through", "KMS admin console"))
