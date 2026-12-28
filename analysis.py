"""Price, volume and mix analysis for a synthetic apparel business.

Run with Python 3. No external packages or data files required.
All prices are in USD. Both periods contain the same products.
"""
from fractions import Fraction

# Product, prior units, prior price, current units, current price
SALES = [
    ("T-shirt", 800, 10, 500, 11),
    ("Polo", 150, 20, 200, 22),
    ("Jacket", 50, 50, 200, 48),
]


def bridge(rows):
    """Measure volume at prior mix, then mix at prior prices, then price."""
    prior_units = sum(row[1] for row in rows)
    current_units = sum(row[3] for row in rows)
    if prior_units <= 0:
        raise ValueError("Prior volume must be positive")
    prior = sum(q * p for _, q, p, _, _ in rows)
    current = sum(q * p for _, _, _, q, p in rows)
    scaled = Fraction(current_units, prior_units) * prior
    at_prior_prices = sum(q * p for _, _, p, q, _ in rows)
    effects = {
        "Volume": scaled - prior,
        "Mix": at_prior_prices - scaled,
        "Price": current - at_prior_prices,
    }
    assert prior + sum(effects.values()) == current
    return prior, effects, current


if __name__ == "__main__":
    start, effects, end = bridge(SALES)
    print(f"Prior revenue    USD {start:,.2f}")
    for label, amount in effects.items():
        print(f"{label:16} USD {float(amount):+,.2f}")
    print(f"Current revenue  USD {end:,.2f}")
    print(f"Revenue growth   {end / start - 1:+.1%}")
