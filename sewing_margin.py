"""Rank garments by contribution per constrained sewing hour."""
from analysis import SALES

# Synthetic variable cost (USD) and sewing minutes per garment.
INPUTS = {"T-shirt": (7, 10), "Polo": (13, 18), "Jacket": (30, 45)}


def rank(sales, inputs):
    """Return product, unit contribution and hourly contribution, highest rate first."""
    results = []
    for product, _, _, _, price in sales:
        cost, minutes = inputs[product]
        if minutes <= 0 or cost < 0:
            raise ValueError(f"Invalid cost or sewing time for {product}")
        margin = price - cost
        results.append((product, margin, margin * 60 / minutes))
    return sorted(results, key=lambda row: row[2], reverse=True)


if __name__ == "__main__":
    print("Product     USD/unit    USD/hour")
    for name, unit, hourly in rank(SALES, INPUTS):
        print(f"{name:<10} {unit:9.2f} {hourly:11.2f}")
