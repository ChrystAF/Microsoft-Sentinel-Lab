# 6. Detect failed logons with KQL (Event 4625)

With logs flowing, you can hunt. Every failed sign-in on Windows is **Event ID 4625**, and
the attacker's source IP is in the `IpAddress` column. KQL (Kusto Query Language) is how you
search Sentinel.

> **Why this matters:** querying logs is a skill you must have to work in security
> operations. Depending on where you work you will use SQL, KQL, or SPL, but they are
> basically the same idea: if you know one, you can easily learn the others. Microsoft and
> Sentinel use **KQL**. You can practice it for free at https://kc7cyber.com/, or in the Cyber
> Range (https://skool.com/cyber-range), which is a full production-like environment with
> hundreds of users and VMs producing lots of logs, a good place to practice sifting through
> logs and seeing what you find.

Run these in **Microsoft Sentinel -> Logs**. The query files are in [`../kql`](../kql).

## All failed logons, newest first
```kusto
SecurityEvent
| where EventID == 4625
| project TimeGenerated, Account, Computer, IpAddress, LogonType, Activity
| sort by TimeGenerated desc
```
`IpAddress` is who tried; `Account` is the username they guessed. On an exposed RDP host you
will see usernames like `administrator`, `admin`, `test`, `user`, `sql` sprayed from many IPs.

![Failed logon (4625) results from the honeypot](../screenshots/06-failed-logons-kql.png)

> **In my run:** the Logs blade would not open from a link, so I ran this exact query (and the
> geo-enriched one in doc 07) in a small workbook,
> [`../workbook/failed-logons-kql-workbook.json`](../workbook/failed-logons-kql-workbook.json),
> against the same workspace. It found two real failed logons from two different public IPs:
> `administrator` from `34.234.77.121` and `guest` from `165.154.10.250`. Both are LogonType 3 (network logon over RDP).

## Count attempts per attacker IP (find the noisiest sources)
```kusto
SecurityEvent
| where EventID == 4625
| summarize Attempts = count() by IpAddress
| sort by Attempts desc
```

## Which usernames are being sprayed
```kusto
SecurityEvent
| where EventID == 4625
| summarize Attempts = count() by Account
| sort by Attempts desc
```

## Attempts over time (see the brute-force waves)
```kusto
SecurityEvent
| where EventID == 4625
| summarize Attempts = count() by bin(TimeGenerated, 1h)
| render timechart
```

> If `IpAddress` shows `-` on some rows, those are local/non-network logons; the RDP
> brute-force attempts (LogonType 3 and 10) carry the real public source IP, which is what we
> map next.

Next: [7. GeoIP watchlist and enrichment](07-geoip-watchlist.md)
