import argparse
import math


def calculate_risk(collateral: float, price: float, borrow: float, threshold: float, decimals: int = 2) -> dict:
    coll_value = collateral * price
    ltv = borrow / coll_value if coll_value > 0 else 0

    liq_price = borrow / (collateral * threshold) if collateral > 0 else float('inf')

    drop_pct = (1 - (liq_price / price)) * 100 if price > 0 else 0

    safe_margin = (coll_value * threshold - borrow) / (coll_value * threshold) * 100 if coll_value * threshold > 0 else 0

    return {
        "collateral_value": round(coll_value, decimals),
        "ltv": round(ltv * 100, decimals),
        "max_ltv_pct": round(threshold * 100, decimals),
        "liquidation_price": round(liq_price, decimals),
        "drop_to_liquidation_pct": round(drop_pct, decimals),
        "safety_margin_pct": round(safe_margin, decimals),
        "status": "LIQUIDATED" if ltv >= threshold else "SAFE" if ltv < threshold * 0.75 else "WARNING",
    }


def main():
    parser = argparse.ArgumentParser(description="DeFi Risk Simulator – LTV & Liquidation Analyzer")
    parser.add_argument("--collateral", type=float, required=True, help="Amount of collateral tokens (e.g. ETH)")
    parser.add_argument("--price", type=float, required=True, help="Current price of the collateral (in USD)")
    parser.add_argument("--borrow", type=float, required=True, help="Amount borrowed (in USD)")
    parser.add_argument("--threshold", type=float, default=0.80, help="Liquidation threshold (e.g. 0.80 for 80%%)")
    args = parser.parse_args()

    result = calculate_risk(args.collateral, args.price, args.borrow, args.threshold)

    print("=== DeFi Risk Simulation ===")
    print(f"  Collateral:             {args.collateral} tokens @ ${args.price:,.2f}")
    print(f"  Borrowed:               ${args.borrow:,.2f}")
    print(f"  Collateral Value:      ${result['collateral_value']:,.2f}")
    print(f"  Current LTV:            {result['ltv']:.2f}%")
    print(f"  Max LTV (threshold):    {result['max_ltv_pct']:.2f}%")
    print(f"  Liquidation Price:      ${result['liquidation_price']:,.2f}")
    print(f"  Drop to Liquidation:    {result['drop_to_liquidation_pct']:.2f}%")
    print(f"  Safety Margin:          {result['safety_margin_pct']:.2f}%")
    print(f"  Status:                 {result['status']}")


if __name__ == "__main__":
    main()