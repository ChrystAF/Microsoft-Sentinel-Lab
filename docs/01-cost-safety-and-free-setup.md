# 1. Free Azure account and cost safety (read this first)

The whole lab can cost **$0**, but Azure is a real cloud that *can* charge you. This page
is how you keep it free. Do not skip it.

## Get an Azure subscription
1. Create a free Azure subscription:
   https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account
2. If Azure does not let you create a free account, you have two options:
   - Create a **paid (pay-as-you-go) subscription** and be careful to shut down or delete your
     resources when you are done (this is what I did; see the rules below).
   - Join the **Cyber Range** (https://skool.com/cyber-range), where you pay a flat fee and get
     access to Azure, Tenable, Defender for Endpoint, courses, labs, weekly lives, and an
     optional cyber internship.
3. After your subscription is created, sign in at https://portal.azure.com.

## Why it can be free
- **Azure free account**: new accounts get **$200 of credit for 30 days**, plus 12 months of
  some free services, plus always-free services. Sign up at
  https://azure.microsoft.com/free. You must add a card for identity verification, but you
  are **not charged** unless you explicitly upgrade to pay-as-you-go.
- **Microsoft Sentinel free trial**: when you first enable Sentinel on a workspace you get a
  **free trial (about 31 days, up to ~10 GB/day of ingestion)**. This lab ingests far less
  than that.
- **The VM**: a small size (for example **B1s** or **B2s**) is cheap, and B1s is in the
  12-month free tier (750 hours/month). This lab only needs the VM running for a few hours.

## The five rules that keep it $0
1. **Use the free account credit** and do not upgrade to pay-as-you-go while you learn.
2. **Pick a small VM size** (B1s or B2s). You do not need anything bigger for a honeypot.
3. **Only run the lab for a short window** (a few hours up to a day is plenty to catch
   attackers). **Stop or delete the VM when you are not using it** - a stopped
   (deallocated) VM does not bill for compute.
4. **Set a budget alert** (below) so Azure emails you if spend approaches a limit.
5. **Delete the whole resource group when you finish** (see
   [docs/09](09-cleanup-to-avoid-charges.md)). This removes the VM, disks, IP, workspace,
   everything, in one click.

## Set a budget alert (do this right after sign-up)
1. In the Azure portal search bar, go to **Cost Management + Billing** -> **Cost Management**
   -> **Budgets** -> **+ Add**.
2. Scope: your subscription. Amount: set a low budget, for example **$5** (or even $1).
3. Set alert thresholds at **50%, 80%, 100%** of the budget and enter your email.
4. Save. Azure will now email you long before you could ever spend the free credit.

> A budget alert does not block spending; it warns you. Combined with deleting resources
> when done, it means you will see any charge coming and can stop it. If you only ever use
> the free credit and delete the resource group, you pay nothing.

## One resource group for everything
When you create the VM (next step), put **all** lab resources in a **single new resource
group**, for example `rg-sentinel-lab`. That way cleanup is one delete. Never scatter lab
resources across resource groups.

## If you see any unexpected charge
Stop/deallocate the VM immediately, then delete the resource group. Check **Cost Management
-> Cost analysis** to see what billed. On a free account with credit, you simply run out of
credit rather than being charged, as long as you have not upgraded to pay-as-you-go.

Next: [2. Deploy the honeypot VM](02-create-honeypot-vm.md)
