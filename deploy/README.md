# How my run was actually built

The docs walk through the portal clicks the tutorial uses. For my run I built the same
lab from the command line instead, so it could be torn down fast and cheaply. This folder
holds the files and commands I ran. The numbered screenshots (`01` to `09`) in
[`../screenshots`](../screenshots) come from this deployment; the `setup-` ones are from my
earlier start in the portal.

| File | What it is |
|---|---|
| `azuredeploy.json` | One ARM template that creates docs 02-05 and 08 in a single deployment |
| `build_watchlist.py` | Builds the `geoip` watchlist CSV (doc 07) from the free DB-IP City Lite database |
| [`../watchlist/geoip-my-run.csv`](../watchlist/geoip-my-run.csv) | The 2-row watchlist it produced and that I uploaded |
| [`../workbook/failed-logons-kql-workbook.json`](../workbook/failed-logons-kql-workbook.json) | The workbook I ran the `kql/` queries in for screenshots 06 and 06b |

## What the template creates (maps to the docs)

| Doc | Resource in `azuredeploy.json` |
|---|---|
| 02 | `corp-honeypot` VM (Standard_F1als_v7, Windows Server 2022 Azure Edition), its VNet, NIC and public IP |
| 03a | NSG `corp-honeypot-nsg` with rule `DANGER_AllowAnyCustomAnyInbound` (priority 100, allow all) |
| 03b | Run Command `disable-firewall`: `Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False` |
| 04 | Sentinel `onboardingStates/default` on the existing `law-sentinel-lab` workspace |
| 05 | `AzureMonitorWindowsAgent` VM extension, DCR `dcr-windows-security-events` (`Security!*` -> `SecurityEvent`), and its association to the VM |
| 08 | The `Honeypot Attack Map` workbook from [`../workbook/attack-map-workbook.json`](../workbook/attack-map-workbook.json) |

## Steps I ran

```bash
# 1. Resource group + workspace (the template expects the workspace to exist)
az group create -n rg-sentinel-lab -l eastus
az monitor log-analytics workspace create -g rg-sentinel-lab -n law-sentinel-lab -l eastus

# 2. Deploy everything else. adminPassword: a strong password; workbookData: the attack-map JSON as a string
az deployment group create -g rg-sentinel-lab -n honeypot-lab \
  --template-file deploy/azuredeploy.json \
  --parameters adminPassword='<strong password>' \
               workbookData="$(cat workbook/attack-map-workbook.json)"
```

The first deployment failed only on the DCR: the `SecurityEvent` table does not exist until
Sentinel is on, and Sentinel was enabled by the same deployment. Running the same deployment a
second time (incremental mode) created the DCR. If you use this template, run it twice or
enable Sentinel first.

```bash
# 3. After attacks arrive: list attacker IPs, build the watchlist, upload it as alias "geoip"
#    (search key "network"), as in docs/07.
python deploy/build_watchlist.py dbip-city-lite.csv.gz attacker-ips.txt countries.json watchlist/geoip-my-run.csv

# 4. Clean up (docs/09)
az group delete -n rg-sentinel-lab --yes
```

`build_watchlist.py` needs the DB-IP City Lite CSV (free download from
https://db-ip.com/db/download/ip-to-city-lite) and a `countries.json` that maps two-letter
country codes to names. It keeps only the IP ranges that contain an attacker IP, so the
watchlist stays tiny.
