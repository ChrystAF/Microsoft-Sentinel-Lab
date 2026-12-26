# 4. Create the Log Analytics Workspace and enable Microsoft Sentinel

Microsoft Sentinel is Azure's cloud SIEM. It sits on top of a **Log Analytics Workspace
(LAW)**, which is the database that actually stores the logs. You create the workspace, then
turn Sentinel on over it.

## 4a. Create the Log Analytics Workspace
1. Azure portal -> search **Log Analytics workspaces** -> **+ Create**.
2. **Resource group**: `rg-sentinel-lab` (the same one as the VM).
3. **Name**: `law-sentinel-lab`.
4. **Region**: the same region as your VM (keeps things simple and avoids cross-region data
   egress).
5. **Review + Create** -> **Create**.

## 4b. Enable Microsoft Sentinel on the workspace
1. Azure portal -> search **Microsoft Sentinel** -> **+ Create** (or **Add**).
2. Select your workspace **law-sentinel-lab** from the list -> **Add**.
3. Sentinel is now enabled on that workspace.

![Microsoft Sentinel overview on the law-sentinel-lab workspace](../screenshots/04-sentinel-enabled.png)

> **In my run:** I created the workspace with `az monitor log-analytics workspace create` and
> enabled Sentinel from the ARM template in [`../deploy`](../deploy) (`onboardingStates/default`).
> The result is the same as the portal steps above.

> **Free trial:** the first time you enable Sentinel on a workspace, the **free trial**
> starts (about 31 days, up to ~10 GB/day). This lab ingests only a small amount, so you stay
> inside the free allowance. Still delete everything when done (docs/09).

Take a moment to look at the architecture: the VM produces logs, the workspace stores them,
and Sentinel (the SIEM) sits on top of the workspace to search and visualize them.

## What you have now
- A workspace (`law-sentinel-lab`) ready to receive logs.
- Sentinel enabled on it, giving you Logs (KQL hunting), Watchlists, and Workbooks.

Nothing is flowing yet, the VM is not connected to the workspace. That is the next step.

Next: [5. Connect Windows Security Events](05-connect-security-events-ama.md)
