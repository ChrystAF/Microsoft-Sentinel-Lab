# GeoIP watchlist

The attack map needs a lookup table that maps IP ranges to coordinates. Sentinel calls this
a **Watchlist**. See [`../docs/07-geoip-watchlist.md`](../docs/07-geoip-watchlist.md) for the
full setup; this folder holds the format reference.

## Files
- **`geoip-sample.csv`** - a tiny 8-row sample that shows the exact column format. This is
  **not** enough for a real map; it only documents the schema.
- **`geoip-my-run.csv`** - the 2-row watchlist from my run (DB-IP City Lite, CC BY 4.0), built by
  [`../deploy/build_watchlist.py`](../deploy/build_watchlist.py) from only the IPs that attacked.
- **`geoip-summarized.csv`** - the full file (~54,000 rows). **You provide this.** It is not
  committed here because it is multi-megabyte (the repo `.gitignore` excludes it).

## Required columns (header row, exactly)
```
network,geoname_id,latitude,longitude,cityname,countryname
```
- `network` - IP range in CIDR notation (e.g. `185.220.101.0/24`). **This is the watchlist search key.**
- `geoname_id` - numeric id (can be any integer; not used by the queries).
- `latitude`, `longitude` - decimal coordinates used to place the dot on the map.
- `cityname`, `countryname` - labels shown on the map and in the by-country chart.

## Where to get the full file (all free)
1. **Tutorial download** - fastest option:
   https://raw.githubusercontent.com/joshmadakor1/lognpacific-public/refs/heads/main/misc/geoip-summarized.csv
2. **MaxMind GeoLite2 (free account)** - download **GeoLite2 City** in CSV, then reshape the
   blocks + locations files into the six columns above (join on `geoname_id`, keep the
   `network`, `latitude`, `longitude`, city and country names).
3. **Community reproductions** of this lab host the same `geoip-summarized.csv`.

Put the full file here as `watchlist/geoip-summarized.csv`, then upload it in Sentinel as a
watchlist with **alias `geoip`** and **search key `network`**.
