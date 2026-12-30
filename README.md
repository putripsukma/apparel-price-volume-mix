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

## Which garment should get the next three hours of sewing time?

**Polos contribute $90 in three hours, compared with $72 for jackets or T-shirts.** A jacket earns twice the contribution of a polo per unit, but takes 2.5 times as long to sew.

| Garment | Price (USD) | Variable cost (USD) | Minutes per unit | Units in 180 min | Contribution (USD) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Polo | 22 | 13 | 18 | 10 | 90 |
| Jacket | 48 | 30 | 45 | 4 | 72 |
| T-shirt | 11 | 7 | 10 | 18 | 72 |

Run `python3 sewing_margin.py` from the repository root. The [script](sewing_margin.py) uses current selling prices and synthetic costs and sewing times. Multiply the hourly rates by three to reproduce the table. Each batch fits exactly into 180 minutes.

### When would jackets catch up?

Change the jacket entry in `INPUTS` from `(30, 45)` to `(30, 36)` and rerun the script. A 20% cut in sewing time allows five jackets in three hours. At $18 each in contribution, they match the $90 from ten polos.

This comparison assumes enough demand, no setup time and sewing as the only production constraint. Contribution covers fixed costs before it becomes profit.
