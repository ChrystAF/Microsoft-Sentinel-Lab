# Microsoft Sentinel Cloud SOC Lab: Honeypot Attack Map

A cloud SOC home lab built on **Microsoft Azure** and **Microsoft Sentinel**. An
internet-exposed Windows VM acts as a honeypot, and attackers on the internet try to log in
to it over RDP. Sentinel (a cloud SIEM) collects the failed logons, KQL queries find them, a
GeoIP watchlist adds each attacker's location, and a workbook plots them on a
**world attack map**.

![Honeypot attack map in Microsoft Sentinel](screenshots/08-attack-map.png)

> [!IMPORTANT]
> **This lab can be done for $0, but Azure is a paid cloud.** Follow
> [docs/01-cost-safety-and-free-setup.md](docs/01-cost-safety-and-free-setup.md) first, and
> [docs/09-cleanup-to-avoid-charges.md](docs/09-cleanup-to-avoid-charges.md) when you finish.
> Use the free Azure credit + the Sentinel free trial, set a budget alert, and **delete the
> resource group when you are done**. Do not leave the honeypot running.

---

## What this demonstrates (SOC analyst skills)

- Deploying and configuring cloud infrastructure in **Microsoft Azure**
- Standing up a **cloud SIEM** (Microsoft Sentinel on a Log Analytics Workspace)
- Shipping Windows Security logs with the **Azure Monitor Agent** + a **Data Collection Rule**
- Threat hunting with **KQL** (Kusto Query Language): finding failed logons (Event 4625)
- **Log enrichment**: joining attacker IPs to geolocation with a Sentinel **Watchlist**
- Building a **Workbook** visualization: a live world map of attack origins
- Reading real attacker behavior (brute-force RDP, sprayed usernames) and cloud cost hygiene

## Architecture

```mermaid
flowchart LR
    subgraph internet [The Internet]
        A[Attackers worldwide]
    end
    subgraph azure [Microsoft Azure]
        VM[Windows Server VM<br/>corp-honeypot<br/>RDP exposed, firewall off]
        LAW[(Log Analytics<br/>Workspace)]
        SEN[Microsoft Sentinel<br/>cloud SIEM]
        WL[GeoIP Watchlist<br/>geoip]
        WB[Attack Map<br/>Workbook]
    end
    A -- failed RDP logons --> VM
    VM -- Security Events via<br/>Azure Monitor Agent + DCR --> LAW
    LAW --- SEN
    WL -. ipv4_lookup enrichment .-> SEN
    SEN --> WB
```

## The build, step by step

| # | Step | Guide |
|---|------|-------|
| 1 | Create a free Azure account and lock in cost safety | [docs/01](docs/01-cost-safety-and-free-setup.md) |
| 2 | Deploy the Windows honeypot VM | [docs/02](docs/02-create-honeypot-vm.md) |
| 3 | Expose it to the internet and disable the Windows firewall | [docs/03](docs/03-expose-vm-disable-firewall.md) |
| 4 | Create the Log Analytics Workspace and enable Microsoft Sentinel | [docs/04](docs/04-log-analytics-and-sentinel.md) |
| 5 | Connect Windows Security Events (Azure Monitor Agent + DCR) | [docs/05](docs/05-connect-security-events-ama.md) |
| 6 | Hunt failed logons with KQL (Event 4625) | [docs/06](docs/06-detect-failed-logons-kql.md) |
| 7 | Import the GeoIP watchlist and enrich the IPs | [docs/07](docs/07-geoip-watchlist.md) |
| 8 | Build the attack-map Workbook | [docs/08](docs/08-attack-map-workbook.md) |
| 9 | Clean up so you are not charged | [docs/09](docs/09-cleanup-to-avoid-charges.md) |

## Repo contents

- `docs/`: the full step-by-step walkthrough.
- `kql/`: every KQL query used (failed logons, geo-enrichment, the map query, bonus hunts).
- `watchlist/`: how to get `geoip-summarized.csv` for free, plus a tiny sample showing the format.
- `workbook/attack-map-workbook.json`: the Sentinel Workbook (import it to get the map).
- `deploy/`: exactly how my run was built: the ARM template, the watchlist script, and the commands.
- `screenshots/`: evidence from my run, one per step.

## Results from my run

The honeypot (`corp-honeypot`, Windows Server 2022, East US) was exposed for about **10 hours**
on Dec 25-26, 2026. Sentinel caught **2 real brute-force attempts from 2 IPs in 2 countries**:

| Time (UTC) | Account tried | Source IP | Location |
|---|---|---|---|
| 2026-12-26 06:18 | `guest` | 165.154.10.250 | Lagos, Nigeria |
| 2026-12-26 08:04 | `administrator` | 34.234.77.121 | Ashburn, United States |

Both were network logons (LogonType 3) against RDP, guessing default Windows account names.
The volume was far lower than the "thousands" these labs often report, likely because it ran
on Christmas night with a short window. Everything was deleted right after the screenshots,
and the whole run cost well under $1.

| Step | Evidence |
|---|---|
| Resource group created (portal) | ![](screenshots/setup-03-create-resource-group.png) |
| Virtual network created (portal) | ![](screenshots/setup-05-create-virtual-network.png) |
| VM deployed | ![](screenshots/01-vm-created.png) |
| NSG open to all inbound | ![](screenshots/02-nsg-allow-all.png) |
| Windows Firewall off | ![](screenshots/03-firewall-off.png) |
| Sentinel enabled | ![](screenshots/04-sentinel-enabled.png) |
| Security events via AMA + DCR | ![](screenshots/05-ama-connector.png) |
| Failed logons (KQL) | ![](screenshots/06-failed-logons-kql.png) |
| Geo-enriched failed logons | ![](screenshots/06b-failed-logons-geo-enriched.png) |
| GeoIP watchlist | ![](screenshots/07-watchlist-geoip.png) |
| Attack map | ![](screenshots/08-attack-map.png) |
| Failed logons by country | ![](screenshots/09-by-country.png) |

## Credits
Based on Josh Madakor's Microsoft Sentinel home-lab tutorial. IP geolocation by
[DB-IP](https://db-ip.com) (City Lite, CC BY 4.0). All reproduction work and documentation
here is my own.
