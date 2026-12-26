# 9. Clean up so you are not charged

This is the most important page for keeping the lab free. When you are done (or taking a
break), remove the resources so nothing keeps billing.

## Option A - you are finished with the lab: delete the resource group
Because everything was created in **one resource group** (`rg-sentinel-lab`), one delete
removes the VM, its disks, the public IP, the network, the Log Analytics Workspace, Sentinel,
the watchlist, and the workbook.

1. Azure portal -> **Resource groups** -> `rg-sentinel-lab`.
2. Click **Delete resource group** at the top.
3. Type the resource group name to confirm -> **Delete**.
4. Wait for it to finish, then refresh and confirm the group is gone.

> This is irreversible, which is exactly what you want for a throwaway honeypot. Take your
> screenshots and notes **before** deleting.

> **In my run:** I deleted `rg-sentinel-lab` right after the last screenshot (about 10 hours
> after deploying). The run cost well under $1.

## Option B - taking a break but want to keep the setup: stop the VM
A **running** VM bills compute; a **stopped (deallocated)** one does not.

1. Azure portal -> your VM -> **Stop**. Make sure the status reads **Stopped (deallocated)**,
   not just "Stopped".
2. Note: the workspace still retains ingested logs (tiny for this lab) and the public IP may
   bill a few cents if it is a static/standard IP. For true $0, use Option A.

## Final checks
- **Cost Management -> Cost analysis**: confirm current cost is ~$0 and nothing is still
  accruing.
- **Resource groups**: confirm `rg-sentinel-lab` is deleted (Option A) or the VM is
  deallocated (Option B).
- If you set a **budget alert** (docs/01), it keeps watching your subscription regardless.

## Reminder
Never leave an internet-exposed, firewall-off VM running longer than you need. Delete it when
the exercise is captured. The portfolio value is in your screenshots and write-up, not in
keeping the cloud resources alive.
