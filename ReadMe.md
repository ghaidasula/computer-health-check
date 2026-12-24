# Computer Health Check

A Python tool that runs basic help desk checks on a computer and saves the results as a report.

## What it checks

- **System:** computer name and operating system version
- **Disk space:** percent free, with a warning below 15%
- **Network:** internet connection first, then DNS

The connection and DNS are checked separately because they need different fixes. If the computer is online but DNS is failing, websites won't load by name even though the internet connection works.

| Result | What it means |
|---|---|
| `[OK] Network: internet and DNS are working` | No network problem found |
| `[WARNING] Network: no internet connection` | Check Wi-Fi, cables, or the router |
| `[WARNING] Network: connected, but DNS is failing` | Check the DNS settings |

## How to run it

You need Python 3. There is nothing else to install.

```bash
python3 health_check.py
```

The report prints in the terminal and is saved as a dated text file in the same folder.

## Example report

This run was done with Wi-Fi turned off:

```
Health check: 2026-12-23 19:21
Computer name: my-macbook
System: Darwin 27.3
[OK] Disk space: 60.6% free
[WARNING] Network: no internet connection
```

On a Mac, the system name appears as "Darwin," which is the core of macOS.

More examples are in [sample_reports](sample_reports).

## Testing

I tested it on a MacBook Pro with Python 3.9.6:

1. Ran it with Wi-Fi on and got the OK result
2. Turned Wi-Fi off to simulate an outage and got the "no internet connection" warning
3. Turned Wi-Fi back on and confirmed it returned to OK

## What I learned

I don't usually use Python, so I learned its syntax while building this. I also learned to check the internet connection before DNS, because a DNS lookup will fail anyway if the computer is offline.