"""Run python3 discounts.py to explore synthetic apparel prices in USD."""
from decimal import Decimal, ROUND_CEILING

from analysis import SALES
from sewing_margin import INPUTS


def minimum_price(cost, target):
    """Round up to cents so the contribution margin meets the target."""
    cost, target = Decimal(str(cost)), Decimal(str(target))
    if cost <= 0 or not 0 <= target < 1:
        raise ValueError("Use positive costs and a margin in [0, 1)")
    return (cost / (1 - target)).quantize(Decimal("0.01"), ROUND_CEILING)


if __name__ == "__main__":
    for target in (0.25, 0.30, 0.35):
        print(f"
Target contribution margin {target:.0%}")
        for name, _, _, _, price in SALES:
            floor = minimum_price(INPUTS[name][0], target)
            room = Decimal(str(price)) - floor
            action = "Max discount" if room >= 0 else "Required increase"
            print(f"{name:8} Minimum ${floor:.2f}  {action} ${abs(room):.2f}")
