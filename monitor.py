"""
Network Device Monitor
======================
Pings a list of network devices and logs their online/offline status
with timestamps to both the terminal and a CSV log file.

Built for use at Axim Government Hospital, Ghana's Western Region,
where monitoring clinical network nodes manually is time-consuming
and delays fault detection.

Author: Rhema
Usage:  python monitor.py
        python monitor.py --devices devices.txt --interval 60 --output log.csv
"""

import subprocess
import platform
import csv
import time
import argparse
import os
from datetime import datetime


def ping(ip_address):
    """
    Ping a single IP address once.
    Returns True if the device responds, False if it does not.
    Works on Windows, macOS, and Linux.
    """
    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "1", "-w", "1000", ip_address]
    else:
        # Linux and macOS
        command = ["ping", "-c", "1", "-W", "1", ip_address]

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    return result.returncode == 0


def load_devices(filepath):
    """
    Load device list from a text file.
    Each line should be:  DeviceName, IP_Address
    Lines starting with # are treated as comments and skipped.

    Example:
        # Axim Hospital Network Devices
        Lab Server, 192.168.1.10
        EHR Terminal 1, 192.168.1.22
    """
    devices = []
    if not os.path.exists(filepath):
        print(f"[ERROR] Device file not found: {filepath}")
        print("        Create a 'devices.txt' file with lines like:")
        print("        Lab Server, 192.168.1.10")
        return devices

    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(",", 1)
            if len(parts) == 2:
                name = parts[0].strip()
                ip = parts[1].strip()
                devices.append({"name": name, "ip": ip})
            else:
                print(f"[WARN] Skipping malformed line: {line}")

    return devices


def scan_devices(devices):
    """
    Ping all devices in the list.
    Returns a list of result dicts with name, ip, status, and timestamp.
    """
    results = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for device in devices:
        is_online = ping(device["ip"])
        status = "ONLINE" if is_online else "OFFLINE"
        results.append({
            "timestamp": timestamp,
            "name": device["name"],
            "ip": device["ip"],
            "status": status
        })

    return results


def print_results(results):
    """
    Print a formatted summary table to the terminal.
    Highlights OFFLINE devices with a warning marker.
    """
    print("\n" + "=" * 60)
    print(f"  Network Status Scan — {results[0]['timestamp']}")
    print("=" * 60)
    print(f"  {'Device':<25} {'IP':<18} {'Status'}")
    print("  " + "-" * 56)

    online_count = 0
    offline_count = 0

    for r in results:
        marker = "  " if r["status"] == "ONLINE" else "! "
        print(f"{marker} {r['name']:<25} {r['ip']:<18} {r['status']}")
        if r["status"] == "ONLINE":
            online_count += 1
        else:
            offline_count += 1

    print("  " + "-" * 56)
    print(f"  Total: {len(results)} devices | "
          f"Online: {online_count} | Offline: {offline_count}")
    print("=" * 60 + "\n")


def write_csv(results, output_file):
    """
    Append scan results to a CSV log file.
    Creates the file with a header row if it does not yet exist.
    """
    file_exists = os.path.exists(output_file)
    fieldnames = ["timestamp", "name", "ip", "status"]

    with open(output_file, "a", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerows(results)


def main():
    parser = argparse.ArgumentParser(
        description="Monitor network devices and log their status."
    )
    parser.add_argument(
        "--devices",
        default="devices.txt",
        help="Path to device list file (default: devices.txt)"
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=0,
        help="Repeat scan every N seconds. 0 = run once and exit (default: 0)"
    )
    parser.add_argument(
        "--output",
        default="network_log.csv",
        help="CSV log file path (default: network_log.csv)"
    )
    args = parser.parse_args()

    print(f"\n  Network Device Monitor")
    print(f"  Device file : {args.devices}")
    print(f"  Log file    : {args.output}")
    print(f"  Interval    : {'Once' if args.interval == 0 else str(args.interval) + 's'}")

    devices = load_devices(args.devices)
    if not devices:
        print("\n  No devices loaded. Exiting.")
        return

    print(f"\n  Loaded {len(devices)} device(s). Starting scan...\n")

    try:
        while True:
            results = scan_devices(devices)
            print_results(results)
            write_csv(results, args.output)

            offline = [r for r in results if r["status"] == "OFFLINE"]
            if offline:
                print(f"  [ALERT] {len(offline)} device(s) offline:")
                for r in offline:
                    print(f"          {r['name']} ({r['ip']})")
                print()

            if args.interval == 0:
                break

            print(f"  Next scan in {args.interval} seconds. Press Ctrl+C to stop.\n")
            time.sleep(args.interval)

    except KeyboardInterrupt:
        print("\n  Monitor stopped by user.")

    print(f"\n  Log saved to: {args.output}\n")


if __name__ == "__main__":
    main()
