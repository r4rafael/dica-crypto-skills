import urllib.request
import json


def fetch_mempool_fees() -> dict | None:
    url = "https://mempool.space/api/v1/fees/recommended"
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            return json.loads(resp.read())
    except Exception as e:
        print(f"Error fetching fees: {e}")
        return None


def fetch_mempool_info() -> dict | None:
    url = "https://mempool.space/api/mempool"
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            return json.loads(resp.read())
    except Exception as e:
        print(f"Error fetching mempool info: {e}")
        return None


def main():
    fees = fetch_mempool_fees()
    info = fetch_mempool_info()

    if fees:
        print("=== Bitcoin Mempool Recommended Fees ===")
        print(f"  Fastest (next block):   {fees.get('fastestFee', '?')} sat/vB")
        print(f"  Half-hour:              {fees.get('halfHourFee', '?')} sat/vB")
        print(f"  Hour:                   {fees.get('hourFee', '?')} sat/vB")
        print(f"  Economy (minimum):      {fees.get('minimumFee', '?')} sat/vB")
    else:
        print("Could not retrieve fee data from mempool.space.")

    if info:
        print("\n=== Mempool State ===")
        print(f"  Count (unconfirmed txs): {info.get('count', '?')}")
        vsize = info.get('vsize', 0)
        print(f"  Total virtual size:      {vsize:,} vB")
        pending = info.get('total_fee', [0])[0] if isinstance(info.get('total_fee'), list) else 0
        print(f"  Total fees pending:      {pending:,} sats")
    else:
        print("Could not retrieve mempool info.")


if __name__ == "__main__":
    main()