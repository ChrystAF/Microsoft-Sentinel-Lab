# Microsoft Sentinel Cloud SOC Lab: Honeypot Attack Map

A cloud SOC home lab built on **Microsoft Azure** and **Microsoft Sentinel**. An
internet-exposed Windows VM acts as a honeypot; real attackers from around the world
hammer it with failed RDP logons. Those logs are shipped into Microsoft Sentinel (a
cloud SIEM), hunted with KQL, enriched with a GeoIP watchlist, and plotted on a live
**global attack map**.

> Built by following the YouTube tutorial **"Cyber Home Lab from ZERO and Catch Attackers!
> Free, Easy, and REAL (Microsoft Sentinel 2025)"** by Josh Madakor
> (https://www.youtube.com/watch?v=g5JL2RIbThM). This repo is my reproduction: the steps,
> queries, watchlist, and workbook needed to build it, plus notes and cost-safety guidance.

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
        VM[Windows 10 VM<br/>honeypot<br/>RDP exposed, firewall off]
        LAW[(Log Analytics<br/>Workspace)]
        SEN[Microsoft Sentinel<br/>cloud SIEM]
        WL[GeoIP Watchlist<br/>geoip-summarized.csv]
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
| 2 | Deploy the Windows 10 honeypot VM | [docs/02](docs/02-create-honeypot-vm.md) |
| 3 | Expose it to the internet and disable the Windows firewall | [docs/03](docs/03-expose-vm-disable-firewall.md) |
| 4 | Create the Log Analytics Workspace and enable Microsoft Sentinel | [docs/04](docs/04-log-analytics-and-sentinel.md) |
| 5 | Connect Windows Security Events (Azure Monitor Agent + DCR) | [docs/05](docs/05-connect-security-events-ama.md) |
| 6 | Hunt failed logons with KQL (Event 4625) | [docs/06](docs/06-detect-failed-logons-kql.md) |
| 7 | Import the GeoIP watchlist and enrich the IPs | [docs/07](docs/07-geoip-watchlist.md) |
| 8 | Build the attack-map Workbook | [docs/08](docs/08-attack-map-workbook.md) |
| 9 | Clean up so you are not charged | [docs/09](docs/09-cleanup-to-avoid-charges.md) |

## Repo contents

- `docs/` - the full step-by-step walkthrough.
- `kql/` - every KQL query used (failed logons, geo-enrichment, the map query, bonus hunts).
- `watchlist/` - how to get `geoip-summarized.csv` for free, plus a tiny sample showing the format.
- `workbook/attack-map-workbook.json` - the Sentinel Workbook (import it to get the map).
- `screenshots/` - drop your own screenshots here as you go (this is your portfolio evidence).

## Results (fill in with your own run)

After a few hours exposed, the honeypot typically logs **thousands** of failed logons from
**dozens of countries**, sprayed against common usernames (`administrator`, `admin`, `test`,
`user`). Add your attack-map screenshot and a short findings write-up here, that is what a
recruiter wants to see.

## Credits
Based on Josh Madakor's tutorial (link above). GeoIP data from MaxMind GeoLite2 / the
tutorial's provided `geoip-summarized.csv`. All reproduction work and documentation here is my own.
