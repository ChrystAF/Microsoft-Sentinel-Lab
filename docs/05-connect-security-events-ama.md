# 5. Connect Windows Security Events (Azure Monitor Agent + DCR)

Now we forward the honeypot's **Windows Security log** (where the failed logons land) into the
Sentinel workspace. The modern way is the **Azure Monitor Agent (AMA)** driven by a **Data
Collection Rule (DCR)**, set up through the **Windows Security Events via AMA** data connector.

## 5a. Install the Windows Security Events solution
1. Azure portal -> **Microsoft Sentinel** -> select `law-sentinel-lab`.
2. Left menu -> **Content hub**.
3. Search **Windows Security Events** -> select it -> **Install**.

## 5b. Open the connector and create a Data Collection Rule
1. Left menu -> **Data connectors**.
2. Search and open **Windows Security Events via AMA** -> **Open connector page**.
3. Click **+ Create data collection rule**.
   - **Rule name**: `dcr-windows-security-events`.
   - **Resource group**: `rg-sentinel-lab`.
4. **Resources** tab: **+ Add resource(s)** -> select your **corp-honeypot** VM -> Apply.
   - Adding the VM here installs the Azure Monitor Agent on it automatically.
5. **Collect** tab: choose **All Security Events** (so every logon event, including the 4625
   failures, is collected).
6. **Review + Create** -> **Create**.

![Data collection rule with the honeypot VM attached](../screenshots/05-ama-connector.png)

> **In my run:** the ARM template in [`../deploy`](../deploy) created the same pieces the
> connector page creates: the Azure Monitor Agent extension, the DCR
> `dcr-windows-security-events` collecting `Security!*` (All Security Events), and the DCR's
> association with `corp-honeypot`. The screenshot shows the VM attached to that DCR.

## 5b-2. Watch the agent get installed
Creating the DCR installs the **Azure Monitor Agent** on the VM for you. To watch it happen,
open the VM -> **Settings** -> **Extensions + applications**: an extension named
`AzureMonitorWindowsAgent` appears and goes to **Provisioning succeeded**.

## 5c. Wait for data, then confirm it is flowing
The agent needs a few minutes to deploy and start sending. Then check in **Logs**:

1. Microsoft Sentinel -> `law-sentinel-lab` -> **Logs**.
2. Run:
   ```kusto
   SecurityEvent
   | summarize count() by EventID
   | sort by count_ desc
   ```
3. You should see rows appear. Once attackers are hitting RDP you will see **EventID 4625**
   (failed logon) climbing. If you see nothing after ~15 minutes, confirm the VM is running,
   the firewall is off, and the DCR lists the VM under Resources.
4. Look at your own VM's failed logons (including the 3 `employee` attempts from doc 03):
   ```kusto
   SecurityEvent
   | where EventID == 4625
   ```

You can now query the Log Analytics Workspace directly, and Sentinel (the SIEM) on top of it.

> The logs land in the **`SecurityEvent`** table. That table name is what all the KQL in this
> repo queries.

Next: [6. Detect failed logons with KQL](06-detect-failed-logons-kql.md)
