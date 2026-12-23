# Distributor model

This folder contains a simulated Indian distributor in INR. The separate US public benchmark is documented in the [overall data-flow diagram](../../01_Project_Requirements/Portfolio_Architecture.md).

## Key relationships

```mermaid
erDiagram
    DISTRIBUTOR ||--o{ OUTLET : serves
    OUTLET ||--o{ SALES : receives
    PRODUCT ||--o{ SALES : identifies
    DISTRIBUTOR ||--o{ TARGETS : owns
    TARGETS ||--o{ SALES : covers
    WAREHOUSE ||--o{ SALES : ships
    DATES ||--o{ SALES : invoices
```

This is a simplified view of the PostgreSQL schema. The [table definitions](../05_SQL/02_Create_Tables.sql) include composite foreign keys and financial checks. The Power BI model instead connects dimensions to each fact independently. Never repeat a plan amount for each invoice line. See the [KPI definitions](KPIs.md) and [model measures](../PowerBI/Measures.md).
