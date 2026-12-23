# FMCG reporting architecture

## Public retail benchmark

US Census Bureau sales series from FRED are public observations in USD millions. The three store groups cover grocery, beverage and health or personal care retailers. Their sum is a selected-channel indicator. It cannot be used to estimate the simulated distributor’s market share.

## Simulated distributor

Navodaya is fictional. Its Indian sales records are denominated in INR. The primary key combines invoice and line number. Each invoice maps to one order. Distributor and calendar month identify a plan row. Aggregate invoice lines to the plan grain before comparing actuals with target.

```mermaid
flowchart TD
    A[FRED series] --> B[Public observations]
    B --> C[PostgreSQL mis_1]
    C --> D[Channel indicators]
    E[Monthly invoice files] --> F[Validated invoice lines]
    G[Master records] --> F
    F --> H[PostgreSQL navodaya_mis]
    I[Distributor plans] --> H
    H --> J[Distributor scorecard]
    F --> K[Operating dashboard inputs]
    I --> K
```

Use the repository root for public SQL and the Synthetic directory for company SQL. Review.xlsx contains the public dashboard and a separate copy of the operating summary. Operations.xlsx is the current company workbook. The historical workbook kept with the original synthetic project predates the product review sheet.

The three-page PBIP project uses disconnected public and operating snapshots. The five-page project under Synthetic uses nine tables and ten relationships. Source definitions are available for inspection. Power BI Desktop execution remains untested. The workbook images are Excel previews.

## Controls

* Check coverage for all three public series on every period date.
* Reconcile gross sales less discount to net sales, then deduct cost of goods to obtain gross profit.
* Count distinct orders. A dispatch more than two calendar days after invoicing is late.
* Calculate fill rate using total packs shipped divided by total packs requested.
* Review the SQL result files and Verification folder for actual test evidence.
