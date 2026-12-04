import sys, os, re, math
sys.path.insert(0, os.path.dirname(__file__))
from data import *
import ipaddress as ip
errs = []
nets = [(s[1], ip.ip_network(s[4])) for s in SUBNETS]
base = ip.ip_network("10.50.0.0/16")
for n, x in nets:
    if not x.subnet_of(base): errs.append(f"{n} outside 10.50.0.0/16")
for i in range(len(nets)):
    for j in range(i + 1, len(nets)):
        if nets[i][1].overlaps(nets[j][1]): errs.append(f"OVERLAP {nets[i][0]} {nets[j][0]}")
allnets = nets + [(o[0], ip.ip_network(o[2])) for o in OUTSIDE]
# sizing: needed = ceil(hosts*(1+g)) + 1 gateway  must fit
for s in SUBNETS:
    x = ip.ip_network(s[4]); usable = x.num_addresses - 2
    need = math.ceil(s[5] * (1 + s[6] / 100)) + (0 if s[1].startswith('P2P') else 1)
    if need > usable: errs.append(f"{s[1]} too small need {need} usable {usable}")
    # smallest prefix check
    hb = max(2, math.ceil(math.log2(need + 2)))
    if 32 - hb != x.prefixlen: print(f"note: {s[1]} min prefix /{32-hb} chosen /{x.prefixlen}")
# static addresses
seen = {}
for k, (a, nn) in STATIC.items():
    A = ip.ip_address(a); N = dict(allnets)[nn]
    if A not in N: errs.append(f"{k} {a} not in {nn}")
    if A in (N.network_address, N.broadcast_address): errs.append(f"{k} {a} is net/bcast")
    if a in seen: errs.append(f"dup {a} {k} {seen[a]}")
    seen[a] = k
# gateway collisions with statics, and statics outside DHCP exclusion
for s in SUBNETS:
    g = gw(s[1])
    if g in seen and not any(t in seen[g] for t in ["CORE-SW1", "CAMPUS-FW1"]): errs.append(f"gw {g} used by {seen[g]}")
# mgmt IPs
for sw, a in MGMT_IP.items():
    N = net(MGMT_NET[ACCESS[sw]["mgmt"]])
    if ip.ip_address(a) not in N or a == gw(MGMT_NET[ACCESS[sw]["mgmt"]]): errs.append(f"mgmt {sw}")
# port plan sanity: counts and port conflicts
from collections import Counter
for sw, d in ACCESS.items():
    c = Counter(p for p, *_ in d["ports"])
    for p, k in c.items():
        if k > 1 or p > 24: errs.append(f"{sw} port {p} x{k}")
    # DHCP capacity per vlan
counts = Counter()
for sw, d in ACCESS.items():
    for p, n, desc, v in d["ports"]:
        if not n.startswith("AP-"): counts[v] += 1
for v, c in sorted(counts.items()):
    s = by_vlan(v)
    pool = ip.ip_network(s[4]).num_addresses - 2 - DHCP_EXCLUDE
    print(f"VLAN {v} {s[1]}: wired devices {c}, planned {s[5]}, DHCP pool {pool}")
    if c != s[5]: errs.append(f"count mismatch vlan {v}: {c} vs {s[5]}")
    if c > pool: errs.append(f"pool too small {v}")
# lab sizes
labs = Counter(n[:4] for d in ACCESS.values() for p, n, *_ in d["ports"] if n.startswith("LAB"))
print("labs", dict(labs))
assert labs == {"LABA": 20, "LABB": 10, "LABC": 15}
# configs: every ip address line inside a known network and not net/bcast
for f in os.listdir(os.path.join(os.path.dirname(__file__), "..", "configs")):
    if not f.endswith(".txt"): continue
    for line in open(os.path.join(os.path.dirname(__file__), "..", "configs", f)):
        m = re.match(r"\s*ip address (\S+) (\S+)", line)
        if m:
            itf = ip.ip_interface(f"{m.group(1)}/{m.group(2)}")
            ok = [n for n, x in allnets if x == itf.network]
            if not ok: errs.append(f"{f}: {line.strip()} not a planned network")
            if itf.ip in (itf.network.network_address, itf.network.broadcast_address): errs.append(f"{f} net/bcast {line}")
print("ERRORS:", errs if errs else "none")
print("Total planned subnets:", len(SUBNETS), "| last used address:", max(x.broadcast_address for _, x in nets))
