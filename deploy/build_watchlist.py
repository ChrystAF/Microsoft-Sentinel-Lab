"""Build a small geoip watchlist CSV covering only the given attacker IPs, from DB-IP City Lite.
Usage: build_watchlist.py <dbip.csv.gz> <ips.txt> <countries.json> <out.csv>
Columns match the repo: network,geoname_id,latitude,longitude,cityname,countryname
"""
import csv, gzip, ipaddress, json, sys

db, ips_path, countries_path, out = sys.argv[1:5]
countries = json.load(open(countries_path, encoding="utf-8-sig"))
ips = sorted({ipaddress.IPv4Address(l.strip()) for l in open(ips_path) if l.strip() and ":" not in l})
rows, i = {}, 0
with gzip.open(db, "rt", encoding="utf-8") as f:
    for r in csv.reader(f):
        if i >= len(ips) or ":" in r[0]:
            break  # file is IPv4 first, sorted by start address
        start, end = ipaddress.IPv4Address(r[0]), ipaddress.IPv4Address(r[1])
        while i < len(ips) and ips[i] < start:
            i += 1  # IP not covered by any range
        while i < len(ips) and start <= ips[i] <= end:
            net = next(n for n in ipaddress.summarize_address_range(start, end) if ips[i] in n)
            rows[str(net)] = [str(net), len(rows) + 1, r[6], r[7], r[5], countries.get(r[3], r[3])]
            i += 1
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["network", "geoname_id", "latitude", "longitude", "cityname", "countryname"])
    w.writerows(rows.values())
print(f"{len(ips)} ips -> {len(rows)} networks")

# self-check: every IP falls inside exactly one written network
nets = [ipaddress.ip_network(k) for k in rows]
missing = [str(ip) for ip in ips if not any(ip in n for n in nets)]
print("unmatched ips:", missing or "none")
