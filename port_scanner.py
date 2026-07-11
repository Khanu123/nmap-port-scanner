import argparse
import json
import re
from datetime import datetime
from pathlib import Path

import nmap


SAFE_TARGET_PATTERN = re.compile(r"^[A-Za-z0-9_.:-]+$")


def validate_target(target: str):
    if not SAFE_TARGET_PATTERN.fullmatch(target):
        raise ValueError("Target contains unsupported characters.")
    return target


def run_scan(target: str, args: str):
    target = validate_target(target)
    nm = nmap.PortScanner()
    print(f"[+] Scanning target: {target}")
    print(f"[+] Using options: {args}\n")

    nm.scan(hosts=target, arguments=args)

    results = {
        "target": target,
        "scan_arguments": args,
        "timestamp_utc": datetime.utcnow().isoformat() + "Z",
        "hosts": []
    }

    for host in nm.all_hosts():
        host_block = {
            "host": host,
            "hostname": nm[host].hostname(),
            "state": nm[host].state(),
            "protocols": {}
        }

        print("=" * 60)
        print(f"Host: {host} ({host_block['hostname']})")
        print(f"State: {host_block['state']}\n")

        for proto in nm[host].all_protocols():
            host_block["protocols"][proto] = {}
            print(f"Protocol: {proto}")

            for port in sorted(nm[host][proto].keys()):
                p = nm[host][proto][port]
                state = p.get("state", "unknown")
                service = p.get("name", "unknown")
                product = p.get("product", "")
                version = p.get("version", "")
                extra = " ".join(x for x in [product, version] if x).strip()

                host_block["protocols"][proto][str(port)] = {
                    "state": state,
                    "service": service,
                    "product": product,
                    "version": version
                }

                # Clean, readable line
                if extra:
                    print(f"  Port {port:<6} {state:<10} {service} {extra}")
                else:
                    print(f"  Port {port:<6} {state:<10} {service}")

            print()

        print("=" * 60)
        results["hosts"].append(host_block)

    return results


def save_reports(results: dict, out_prefix: str):
    out_path = Path(out_prefix)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # JSON
    json_path = f"{out_path}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"[+] Saved JSON report: {json_path}")

    # Markdown
    md_path = f"{out_path}.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(f"# Port Scan Report\n\n")
        f.write(f"- **Target:** {results['target']}\n")
        f.write(f"- **Arguments:** `{results['scan_arguments']}`\n")
        f.write(f"- **Time (UTC):** {results['timestamp_utc']}\n\n")

        for h in results["hosts"]:
            f.write(f"## Host: {h['host']} ({h['hostname']})\n")
            f.write(f"- **State:** {h['state']}\n\n")
            for proto, ports in h["protocols"].items():
                f.write(f"### Protocol: {proto}\n\n")
                f.write("| Port | State | Service | Product | Version |\n")
                f.write("|---:|---|---|---|---|\n")
                for port, pdata in ports.items():
                    f.write(
                        f"| {port} | {pdata['state']} | {pdata['service']} | "
                        f"{pdata.get('product','')} | {pdata.get('version','')} |\n"
                    )
                f.write("\n")

        f.write("\n---\n")
        f.write("**Disclaimer:** For educational and authorised security testing only.\n")

    print(f"[+] Saved Markdown report: {md_path}")


def main():
    parser = argparse.ArgumentParser(description="Python Nmap Port Scanner (authorised use only)")
    parser.add_argument("target", help="IP or domain to scan (e.g. scanme.nmap.org)")
    parser.add_argument("--args", default="-sS -sV", help="Nmap arguments (default: -sS -sV)")
    parser.add_argument("--out", default="scan_report", help="Output file prefix (default: scan_report)")
    parser.add_argument("--no-save", action="store_true", help="Do not save reports")
    cli = parser.parse_args()

    try:
        results = run_scan(cli.target, cli.args)
    except ValueError as exc:
        raise SystemExit(f"Invalid target: {exc}") from exc

    if not cli.no_save:
        save_reports(results, cli.out)


if __name__ == "__main__":
    main()
