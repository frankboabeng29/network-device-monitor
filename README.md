# Network Device Monitor

A Python command-line tool that pings network devices and logs their
online/offline status to the terminal and a CSV file.

Built to automate daily network monitoring at **Axim Government Hospital**
in Ghana's Western Region, where 40+ clinical network nodes must be checked
manually each morning before patient services begin. Downtime on the EHR
server or lab systems directly delays patient care.

---

## What it does

- Pings every device in your `devices.txt` list
- Prints a formatted status table to the terminal
- Flags OFFLINE devices with a visible alert
- Appends every scan to a timestamped CSV log file
- Optionally repeats on a set interval (e.g. every 5 minutes)

## Sample output

```
============================================================
  Network Status Scan — 2026-03-18 06:14:03
============================================================
  Device                    IP                 Status
  --------------------------------------------------------
   Main Router              192.168.1.1        ONLINE
   EHR Server               192.168.1.10       ONLINE
!  Lab Information System   192.168.1.11       OFFLINE
   Reception Terminal 1     192.168.1.20       ONLINE
  --------------------------------------------------------
  Total: 4 devices | Online: 3 | Offline: 1
============================================================

  [ALERT] 1 device(s) offline:
          Lab Information System (192.168.1.11)
```

---

## Installation

No external packages required. Uses Python standard library only.

```bash
# Clone the repository
git clone https://github.com/your-username/network-device-monitor.git
cd network-device-monitor
```

Python 3.6 or higher required. Works on Windows, macOS, and Linux.

---

## Usage

**1. Edit `devices.txt`** with your actual device names and IP addresses:

```
# Format: Device Name, IP Address
EHR Server,    192.168.1.10
Main Router,   192.168.1.1
Lab System,    192.168.1.11
```

**2. Run a single scan:**

```bash
python monitor.py
```

**3. Run continuously every 60 seconds:**

```bash
python monitor.py --interval 60
```

**4. Specify custom files:**

```bash
python monitor.py --devices my_devices.txt --output my_log.csv --interval 300
```

### All options

| Flag | Default | Description |
|------|---------|-------------|
| `--devices` | `devices.txt` | Path to device list file |
| `--interval` | `0` (run once) | Repeat scan every N seconds |
| `--output` | `network_log.csv` | CSV log output file |

---

## CSV log format

Each scan appends rows to the log file:

```
timestamp,name,ip,status
2026-03-18 06:14:03,EHR Server,192.168.1.10,ONLINE
2026-03-18 06:14:03,Lab Information System,192.168.1.11,OFFLINE
```

This log can be opened in Excel or Google Sheets for trend analysis —
useful for identifying devices that go offline repeatedly and may need
hardware attention.

---

## Project context

This is **Project 1** in a portfolio of network security tools built as
part of preparation for a PhD in network engineering, focused on
AI-driven network security for healthcare infrastructure in
resource-constrained environments.

Related projects in this portfolio:
- Project 2: [Port Scanner](../port-scanner)
- Project 3: [Log File Analyser](../log-analyser)
- Project 5: [Network Traffic Analyser](../traffic-analyser)
- Project 6: [Anomaly Detection Demo](../anomaly-detection)

---

## Author

**Rhema** — IT Manager, Axim Government Hospital | PhD applicant  
Ghana's Western Region | University of Wyoming  
[github.com/your-username](https://github.com/your-username)
