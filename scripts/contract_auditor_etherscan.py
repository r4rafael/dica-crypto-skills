import urllib.request
import json
import re
import argparse

DANGER_PATTERNS = [
    (r"(proxy|upgradeable|delegatecall)", "Upgradeable proxy pattern (risk: admin can change logic)"),
    (r"(unrestricted_mint|mint\s*\(.*address.*\d+)", "Unrestricted minting (risk: infinite token supply)"),
    (r"(pause|emergencyStop)", "Pause/stop function (risk: funds can be frozen)"),
    (r"(selfdestruct|suicide)", "Selfdestruct (risk: contract can be destroyed)"),
    (r"(transferOwnership\s*\(.*address)", "Ownership transfer (risk: centralised control)"),
    (r"(withdraw\s*\(.*address.*[^)]+)", "Withdraw function (risk: siphoning funds)"),
    (r"(timelock)", "Timelock found (good — adds safety delay)"),
]

BLOCKSCOUT_API_TEMPLATE = "https://{chain}.blockscout.com/api/v2/smart-contracts/{address}"

CHAINS = {
    "eth": "eth",
    "bsc": "bsc",
    "polygon": "polygon",
    "avalanche": "avalanche",
    "arbitrum": "arbitrum",
    "optimism": "optimism",
    "gnosis": "gnosis",
    "celo": "celo",
    "base": "base",
}


def fetch_contract_source(address: str, chain: str = "eth") -> str | None:
    base = BLOCKSCOUT_API_TEMPLATE.format(chain=CHAINS.get(chain, chain), address=address)
    url = base + "?fields=source_code,compiler_version,name"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            source = data.get("source_code", None)
            if source:
                return source
            print("Contract found but source_code field is empty.")
            return None
    except urllib.error.HTTPError as e:
        print(f"Blockscout ({chain}) returned HTTP {e.code}: {e.reason}")
        print("Tip: try a different chain with --chain (e.g. --chain base) or use Etherscan with an API key.")
        return None
    except Exception as e:
        print(f"Error fetching from Blockscout ({chain}): {e}")
        return None


def analyze_source(source: str) -> list[dict]:
    findings = []
    for pattern, description in DANGER_PATTERNS:
        matches = re.findall(pattern, source, re.IGNORECASE)
        if matches:
            findings.append({
                "pattern": pattern,
                "description": description,
                "occurrences": len(matches),
            })
    return findings


def main():
    parser = argparse.ArgumentParser(description="Smart Contract Auditor (Blockscout)")
    parser.add_argument("--address", type=str, required=True, help="Contract address to audit")
    parser.add_argument("--chain", type=str, default="eth", help=f"Chain name. Options: {', '.join(CHAINS.keys())}")
    args = parser.parse_args()

    print(f"Auditing contract: {args.address} on {args.chain}\n")

    source = fetch_contract_source(args.address, args.chain)
    if not source:
        print("Could not fetch contract source code. The contract may not be verified.")
        return

    print("Contract source code retrieved. Analysing for dangerous patterns...\n")
    findings = analyze_source(source)

    if not findings:
        print("No dangerous patterns detected. This contract looks clean.")
        return

    print(f"Found {len(findings)} potential risk(s):\n")
    for f in findings:
        icon = "⚠️" if "timelock" not in f["pattern"].lower() else "✅"
        print(f"  {icon} {f['description']} ({f['occurrences']} occurrence(s))")


if __name__ == "__main__":
    main()