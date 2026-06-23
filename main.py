import argparse
import socket
from scanner import scan
import json
from datetime import datetime

def save_results(results, host, filename):
    data = {
        "target": host,
        "scan_time": datetime.now().isoformat(),
        "open_ports": [
            {"port": p, "service": s, "banner": b}
            for p, s, b in results
        ]
    }
    if filename.endswith(".json"):
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
    else:
        with open(filename, "w") as f:
            f.write(f"Scan report: {host}\n")
            f.write(f"Date: {data['scan_time']}\n\n")
            for p, s, b in results:
                f.write(f"  {p}/tcp  OPEN  {s}  {b}\n")
COMMON_PORTS = [21,22,23,25,53,80,110,143,443,
                445,3306,3389,5432,6379,8080,8443]

def resolve_host(host: str) -> str:
    try:
        return socket.gethostbyname(host)
    except socket.gaierror as e:
        raise SystemExit(f"Cannot resolve host: {e}")

def parse_ports(port_arg: str) -> list[int]:
    if "-" in port_arg:
        start, end = port_arg.split("-")
        return list(range(int(start), int(end)+1))
    return [int(p) for p in port_arg.split(",")]

def main():
    parser = argparse.ArgumentParser(
        description="Port Scanner — educational tool"
    )
    parser.add_argument("host", help="Target host or IP")
    parser.add_argument("-p", "--ports",
        help="Ports: 80,443 | 1-1024 | common (default: common)",
        default="common")
    parser.add_argument("-t", "--timeout",
        type=float, default=1.0, help="Timeout per port (seconds)")
    parser.add_argument("--threads",
        type=int, default=100, help="Max concurrent threads")
    parser.add_argument("-o", "--output",
        help="Save results to file (.txt or .json)")

    args = parser.parse_args()
    ip = resolve_host(args.host)
    ports = COMMON_PORTS if args.ports == "common" else parse_ports(args.ports)

    results = scan(ip, ports, args.timeout, args.threads)

    if args.output:
        save_results(results, args.host, args.output)
        print(f"\nResults saved to {args.output}")

if __name__ == "__main__":
    main()