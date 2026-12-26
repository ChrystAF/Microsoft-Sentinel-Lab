# 2. Deploy the Windows honeypot VM

The honeypot is an ordinary Windows VM in Azure. We will deliberately make it easy to reach
so attackers find it and try to log in. (It holds nothing valuable and gets deleted at the
end, which is what makes a honeypot safe.)

## 2a. Create a resource group and virtual network
Start by making a container for everything in the lab, then a network for the VM to live in.

1. In https://portal.azure.com, search for **resource group** and open **Resource groups**.

   ![Searching the portal for resource groups](../screenshots/setup-01-search-resource-groups.png)

2. A new subscription has none yet. Click **+ Create**.

   ![The empty Resource groups page](../screenshots/setup-02-resource-groups-empty.png)

3. Pick your subscription, name the group, choose a region, then **Review + create** ->
   **Create**. I used `RG-SOC-Lab` in **East US 2**.

   ![Creating the RG-SOC-Lab resource group](../screenshots/setup-03-create-resource-group.png)

4. Search for **virtual** and open **Virtual network**.

   ![Searching the portal for virtual networks](../screenshots/setup-04-search-virtual-network.png)

5. **+ Create**, select the same subscription and resource group, name the network, and keep
   the same region. I used `Vnet-SOC-Lab`. Accept the default address space, then
   **Review + create** -> **Create**.

   ![Creating the Vnet-SOC-Lab virtual network](../screenshots/setup-05-create-virtual-network.png)

When you create the VM below, put it in this resource group and this virtual network.

> **In my run:** these five screenshots are from when I started the lab in the portal. I then
> rebuilt it from the command line ([`../deploy`](../deploy)), which created its own resource
> group (`rg-sentinel-lab`) and network (`vnet-soc-lab`) in East US, so `RG-SOC-Lab` stayed
> empty and was deleted at the end.

## 2b. Create the VM
1. Azure portal -> search **Virtual machines** -> **+ Create** -> **Azure virtual machine**.
2. **Basics** tab:
   - **Subscription**: your free subscription.
   - **Resource group**: the one from 2a (for example `RG-SOC-Lab`). Everything goes here so
     cleanup is one delete.
   - **Virtual machine name**: `corp-honeypot`.
   - **Region**: the same region as the resource group and virtual network.
   - **Image**: **Windows Server 2022 Datacenter: Azure Edition** (what I used), or Windows 10/11.
     Any Windows image works.
   - **Size**: choose a small, cheap size such as **B1s** or **B2s**. Click "See all sizes" if it
     is not listed. (B2s is a bit snappier over RDP; B1s is in the free tier.)
   - **Administrator account**: username `labadmin`, and a strong password you control.
     > Use a strong password here. This account is real; only the lab's *monitoring* is the
     > point, you are not trying to get your own admin account cracked.
   - **Inbound port rules**: allow **RDP (3389)** for now so you can log in. We widen this in
     the next step.
3. **Disks**: Standard SSD or Standard HDD is fine (cheapest).
4. **Networking**: select the virtual network from 2a and its default subnet; keep the rest
   default (it adds a public IP and
   a Network Security Group). Make sure a **public IP** is assigned, the honeypot must be
   reachable from the internet.
5. Leave the rest default. **Review + create** -> **Create**.
6. When it finishes, open the VM blade and note its **Public IP address**.

![Honeypot VM overview with its public IP](../screenshots/01-vm-created.png)

> **In my run:** B1s/B2s were restricted for my subscription in East US, so I used
> **Standard_F1als_v7** (1 vCPU, 2 GB, about $0.08/hour with the Windows license) and the
> **Windows Server 2022 Datacenter Azure Edition** image. The VM was named `corp-honeypot` and was created from the ARM template in
> [`../deploy`](../deploy) instead of the portal wizard, so I skipped the RDP login below.

## Log in once to confirm it works
1. VM blade -> **Connect** -> **RDP** -> **Download RDP File**, open it, and sign in as
   `labadmin` with your password.
2. You now have a Windows desktop in the cloud. Leave it; the next step makes it a honeypot.

## Cost note
When you pick the size, the portal shows the **monthly cost of leaving the VM on 24/7**. You
only need it for a few hours, so shut it off when you are done. (In the Cyber Range the size is
limited and they cover the back-end cost.)

A running VM bills per hour (tiny on B1s/B2s). When you are not actively watching the lab,
**Stop (deallocate)** the VM from its blade so it does not bill compute, or just finish the
lab in one sitting and delete everything after.

Next: [3. Expose the VM and disable its firewall](03-expose-vm-disable-firewall.md)
