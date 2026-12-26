# 7. GeoIP watchlist and geolocation enrichment

Look at the `SecurityEvent` logs in the workspace first: there is **no location data**, only
the IP address. We can use the IP address to derive the location.

A failed-logon event tells you the attacker's **IP address**, not where they are. A
**Watchlist** is a lookup table you upload to Sentinel; we upload a GeoIP table that maps IP
ranges to latitude/longitude/city/country, then join it to the 4625 events so every attacker
gets a location. That is what makes the map possible.

## 7a. Get the GeoIP data (`geoip-summarized.csv`) - free
You need a CSV that maps IP network ranges to coordinates. Any of these work:

- **From the tutorial (quickest, free):** download `geoip-summarized.csv` (about 54,000 rows):
  https://raw.githubusercontent.com/joshmadakor1/lognpacific-public/refs/heads/main/misc/geoip-summarized.csv
- **DIY from MaxMind (free):** create a free MaxMind account, download **GeoLite2 City**
  (CSV), and reshape it to the columns below. Free, but more work.
- Community repos that reproduce this lab also host the same `geoip-summarized.csv`.

The file must have these **column headers** (this is the schema the queries and workbook
expect). See [`../watchlist/geoip-sample.csv`](../watchlist/geoip-sample.csv) for a tiny
example of the exact format:

```
network,geoname_id,latitude,longitude,cityname,countryname
```
- `network` - an IP range in CIDR form, e.g. `41.188.0.0/16` (this is the **search key**)
- `latitude`, `longitude` - coordinates for the map
- `cityname`, `countryname` - human-readable location

> Place your real, full `geoip-summarized.csv` in the `watchlist/` folder locally, but do
> **not** commit the full multi-megabyte file to GitHub (the repo's `.gitignore` already
> excludes it). Only the small sample is committed, to show the format.

## 7b. Create the Watchlist in Sentinel
1. Microsoft Sentinel -> `law-sentinel-lab` -> **Watchlist** -> **+ Add new**.
2. **General**:
   - **Name**: `geoip`
   - **Alias**: `geoip`  (the queries call `_GetWatchlist("geoip")`, so the alias must be exactly `geoip`)
3. **Source**:
   - **Source type**: `Local file`.
   - **Number of lines before row with headings**: `0`.
   - Upload `geoip-summarized.csv`.
   - **Search key**: select **`network`**.
4. **Review + Create**. Let the watchlist fully import: there should be roughly **54,000 rows**
   in total, which takes a few minutes.

> In real life this location data would come from a live source, or your service provider
> would keep it updated automatically on the back end.

![The geoip watchlist in Sentinel with search key network](../screenshots/07-watchlist-geoip.png)

> **In my run:** I built the watchlist from the free **DB-IP City Lite** database (CC BY 4.0),
> keeping only the IP ranges that actually attacked the honeypot. That kept the upload tiny
> (2 rows) while using the same six columns. The script is
> [`../deploy/build_watchlist.py`](../deploy/build_watchlist.py) and the exact file I uploaded is
> [`../watchlist/geoip-my-run.csv`](../watchlist/geoip-my-run.csv).

## 7c. Enrich the failed logons with location
Now join the events to the watchlist with the `ipv4_lookup` plugin (it matches each
`IpAddress` to the CIDR in the `network` column). Query file:
[`../kql/02-failed-logons-geo-enriched.kql`](../kql/02-failed-logons-geo-enriched.kql).

```kusto
let GeoIPDB_FULL = _GetWatchlist("geoip");
SecurityEvent
| where EventID == 4625
| order by TimeGenerated desc
| evaluate ipv4_lookup(GeoIPDB_FULL, IpAddress, network)
| project TimeGenerated, Account, AttackerIP = IpAddress, City = cityname, Country = countryname, latitude, longitude
```

To look at one attacker, filter on their IP address:

```kusto
let GeoIPDB_FULL = _GetWatchlist("geoip");
let WindowsEvents = SecurityEvent
    | where IpAddress == "<attacker IP address>"
    | where EventID == 4625
    | order by TimeGenerated desc
    | evaluate ipv4_lookup(GeoIPDB_FULL, IpAddress, network);
WindowsEvents
```

Every failed logon now carries a city and country. That is the dataset the attack-map
workbook plots.

![Failed logons enriched with city, country and coordinates](../screenshots/06b-failed-logons-geo-enriched.png)

Next: [8. Build the attack-map workbook](08-attack-map-workbook.md)
