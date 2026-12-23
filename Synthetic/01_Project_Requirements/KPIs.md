# KPI definitions
Use accepted lines by invoice date. Prices exclude GST. Compute each amount in INR at line precision. Report money to two decimals. Round the discount half up to paise. Rates with no valid denominator are unavailable.

| Metric | Definition | Use |
|---|---|---|
| Gross sales | Sum of shipped packs × price | Pre-discount sales |
| Discount | Sum of rounded line gross × discount_bp / 10000 | Gross-to-net bridge |
| Discount rate | Total discounts / gross | Weighted discount burden |
| Net sales | Gross minus discounts | Compare to plan |
| Cost | Sum of shipped packs × unit cost | Historical product cost |
| Gross profit and margin | Net less cost, then divide profit by net | Category economics |
| Orders | Distinct order IDs | One invoice per order |
| Average order value | Selected net sales / distinct orders | Within a SKU filter, contribution per order |
| On-time dispatch | One minus orders dispatched over two calendar days after invoice / orders | Invoice date starts day zero |
| Fill rate | Total shipped packs / requested packs | Quantity fulfilment |
| Attainment | Net / planned net | Aggregate both at distributor-month or higher |
| Gap | Net minus plan | Negative means shortfall |
| Growth | Current net divided by comparable previous period net less one | Adjacent month or same period last year |
| Underperformance | Attainment strictly below 90% | Simulated management policy |

Use whole months for targets. Plans follow seasonal weights and territory potential, independent of realised sales. A distributor with a plan and zero sales scores zero. Do not allocate targets to products, outlets or representatives. Rank by net sales descending and show tied ranks.
