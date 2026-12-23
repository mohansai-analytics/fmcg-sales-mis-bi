# PostgreSQL 16.2
Run 01_Create once in a maintenance database. Connect to mis_1 and run 02_Load then 03_Analysis and 04_Validate with psql from the repository root, stopping on errors. The two import commands read local CSVs. Testing used single-user PostgreSQL with equivalent server-side COPY paths. All 418 period results matched independent decimal calculations within 0.000001. Standalone database creation was performed by the test runner.

```mermaid
erDiagram
    SERIES ||--o{ OBSERVATIONS : identifies
    SERIES { text series_id PK
              text label
              text unit }
    OBSERVATIONS { date period PK
                    text series_id PK,FK
                    decimal amount }
```

The queries show series coverage, prior-year changes, largest sequential changes and typical period values by year. Annual means are period averages. Exclude incomplete years for annual comparisons.
