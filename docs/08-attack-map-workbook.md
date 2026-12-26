# 8. Build the attack-map Workbook

A **Workbook** is Sentinel's dashboard tool. We import a ready-made workbook that runs the
attack-map query and draws the world map. The file is
[`../workbook/attack-map-workbook.json`](../workbook/attack-map-workbook.json).

## Import the workbook
1. Microsoft Sentinel -> `law-sentinel-lab` -> **Workbooks**.
2. **+ Add workbook** (creates a new one) -> click **Edit**.
3. Delete the prepopulated elements, then **Add** -> **Add query** to add a "Query" element.
4. Open the **Advanced Editor** (the `</>` icon), delete everything in it, paste the entire
   contents of `workbook/attack-map-workbook.json` (the tutorial calls this file `map.json`),
   and click **Apply**.
5. Click **Done Editing**, then **Save** (give it a name like `Honeypot Attack Map` and pick
   `rg-sentinel-lab` / your region).

> **In my run:** the ARM template in [`../deploy`](../deploy) saved this same JSON as the
> `Honeypot Attack Map` workbook, so I skipped the paste-and-save steps.

## What you should see
Look at three things: the **query** (the same geo-enriched 4625 query from doc 07), the **map
settings** (latitude/longitude columns, bubble size from the failure count), and the **map**.

- A **world map** with bubbles at each attacker location. Bigger / redder bubbles = more
  failed logons from that spot.
- A **bar chart** of failed logons by country underneath.

![Honeypot attack map showing Lagos and Ashburn](../screenshots/08-attack-map.png)

![Failed logons by country: Nigeria 1, United States 1](../screenshots/09-by-country.png)

If the map is empty:
- Confirm the **watchlist alias is exactly `geoip`** and its search key is `network`.
- Confirm you actually have 4625 events: run `SecurityEvent | where EventID == 4625 | count`.
- Give attackers time, a freshly exposed VM may take 30-120 minutes to start getting hit.
- Widen the workbook's **Time Range** (top of the workbook) to Last 24 hours.

## Make it yours (portfolio)
- Let it run a few hours, then take a screenshot of the populated map and save it in
  [`../screenshots`](../screenshots).
- Add a short findings note to the main README: how many attempts, how many countries, the
  top source countries, and the most-sprayed usernames.

Next: [9. Clean up so you are not charged](09-cleanup-to-avoid-charges.md)
