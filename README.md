# How did apparel revenue grow while unit sales fell?

**Python · Sales analytics · Synthetic data**

Revenue rose **44.4%** even as sales fell from 1,000 to 900 garments. Jackets grew from 5% to 22.2% of units sold. That shift toward a higher-priced product more than offset the loss in volume, even though the price of a jacket fell from $50 to $48.

This example explores a question from [my sales dashboard](https://putrisukma.online/#originals) using a separate, fictional dataset. It contains no client or company records.

## What explains the $6,000 increase?

| Step | Change (USD) | Revenue (USD) |
| --- | ---: | ---: |
| Prior period | — | 13,500 |
| Reduce volume by 10% at the original product mix and prices | −1,350 | 12,150 |
| Apply the new product mix at original prices | +6,850 | 19,000 |
| Apply new selling prices | +500 | 19,500 |

The order matters. This method measures price changes using current quantities. The script checks that all three effects add up to the observed revenue change.

## Reproduce the analysis

Run `python3 analysis.py` from the repository directory. The [script](analysis.py) uses only the Python standard library. Edit the SALES rows to try different quantities and prices.

| Product | Prior units | Prior price (USD) | Current units | Current price (USD) |
| --- | ---: | ---: | ---: | ---: |
| T-shirt | 800 | 10 | 500 | 11 |
| Polo | 150 | 20 | 200 | 22 |
| Jacket | 50 | 50 | 200 | 48 |

## Production decision

Before shifting more production time to jackets, I’d compare contribution margin per sewing hour across all three products. A jacket brings in more revenue per unit, but it may also require more fabric and labor. The sales data alone cannot establish profitability.
