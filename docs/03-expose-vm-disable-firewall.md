# 3. Expose the VM to the internet and disable its firewall

To catch attackers, the honeypot has to be findable and has to answer them. Two changes do
that: open the cloud firewall (Network Security Group) to all inbound traffic, and turn off
the Windows firewall inside the VM so it responds to every probe.

> This is intentionally insecure, which is the entire point of a honeypot. Only ever do this
> to a throwaway VM that holds nothing and that you will delete. Never do it to a real machine.

## 3a. Open the Network Security Group (NSG) to all inbound
1. Azure portal -> your VM -> **Networking** (or **Network settings**).
2. Under **Inbound port rules**, delete the restrictive default RDP rule, or add a new rule
   that allows everything:
   - **+ Add inbound port rule**
   - **Source**: `Any`
   - **Source port ranges**: `*`
   - **Destination**: `Any`
   - **Destination port ranges**: `*`
   - **Protocol**: `Any`
   - **Action**: `Allow`
   - **Priority**: a low number like `100` (so it wins)
   - **Name**: `DANGER_AllowAnyCustomAnyInbound`
3. Save. The VM is now reachable on every port from anywhere. This is what lets scanners and
   brute-forcers reach RDP (3389).

![NSG inbound rule allowing all traffic at priority 100](../screenshots/02-nsg-allow-all.png)

## 3b. Turn off the Windows firewall inside the VM
1. RDP into the VM as `labadmin`.
2. Open **Run** (Win+R), type `wf.msc`, Enter (Windows Defender Firewall with Advanced Security).
3. Click **Windows Defender Firewall Properties**.
4. For **Domain Profile**, **Private Profile**, and **Public Profile**, set **Firewall state**
   to **Off**. Apply each, then OK.
   - Fast alternative in an elevated PowerShell:
     ```powershell
     Set-NetFirewallProfile -Profile Domain,Private,Public -Enabled False
     ```
5. Now the VM answers pings and connection attempts on all ports, so attackers' tooling sees
   it as a live, exposed host.

![All three Windows Firewall profiles set to Enabled = False](../screenshots/03-firewall-off.png)

> **In my run:** I ran the PowerShell command above through Azure **Run Command** instead of
> RDP. The screenshot is that command's real output from the VM.

## Confirm it is exposed
From your own machine you can test that it responds (for example `ping <public-ip>`). Within
a short time (minutes to a couple of hours) automated scanners on the internet will begin
trying to log in over RDP. Those attempts become **Event ID 4625** (failed logon) entries in
the VM's Security log, which is exactly what we are about to collect.

Next: [4. Log Analytics Workspace and Microsoft Sentinel](04-log-analytics-and-sentinel.md)
