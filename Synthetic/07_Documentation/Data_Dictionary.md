# Data dictionary

Raw columns match the first 19 fields of sales. Dates use ISO 8601 after correction. All IDs except invoice and order_id are integers. Monetary fields use two decimals. Master text is synthetic except geographic labels.

## dates

| Field | Meaning |
|---|---|
| day_id | Unique calendar date |
| month_start | First day of reporting month |
| quarter_no | Calendar quarter from 1 to 4 |
| week_monday | Monday of the week containing day_id |

## distributor

| Field | Meaning |
|---|---|
| dist_id | Distributor identifier |
| distributor | Fictional distribution company |
| geo_id | Territory key shared by distributor and outlet |
| rep_id | Assigned sales representative key |
| warehouse_id | Dispatch hub identifier |

## outlet

| Field | Meaning |
|---|---|
| outlet_id | Retail outlet identifier |
| outlet | Fictional outlet display name |
| dist_id | Distributor identifier |
| channel | General, Modern or Institutional |

## product

| Field | Meaning |
|---|---|
| sku | Product key including package size |
| product | Canonical product description including pack size |
| category | Product family |
| list_inr | Base pack price before annual price change |
| cost_inr | Reference cost per pack in INR |

## rep

| Field | Meaning |
|---|---|
| rep_id | Assigned sales representative key |
| rep_name | Fictional representative name |

## targets

| Field | Meaning |
|---|---|
| month_start | First day of reporting month |
| dist_id | Distributor identifier |
| geo_id | Territory key shared by distributor and outlet |
| target_inr | Planned net sales for one distributor and month |

## territory

| Field | Meaning |
|---|---|
| geo_id | Territory key shared by distributor and outlet |
| state | Indian state or union territory |
| market | City or urban market within state |

## warehouse

| Field | Meaning |
|---|---|
| warehouse_id | Dispatch hub identifier |
| hub | Warehouse location label |

## sales

| Field | Meaning |
|---|---|
| invoice | Unique invoice header reference repeated across items |
| line_no | Item sequence within invoice |
| order_id | Order reference in one-to-one correspondence with invoice |
| order_date | Order placement day |
| invoice_date | Date sales are recognised |
| dispatch_date | Warehouse release day |
| geo_id | Territory key shared by distributor and outlet |
| dist_id | Distributor identifier |
| outlet_id | Retail outlet identifier |
| rep_id | Assigned sales representative key |
| warehouse_id | Dispatch hub identifier |
| sku | Product key including package size |
| requested | Requested selling packs before shortage |
| packs | Shipped selling packs |
| price | Selling price per pack before discount in INR |
| unit_cost | Cost per shipped pack in INR at billing |
| discount_bp | Basis points of gross sales, 100 equals one percent |
| state | Indian state or union territory |
| product | Canonical product description including pack size |
| gross | Shipped packs times unit selling price in INR |
| discount | Line discount in INR rounded half up |
| net | Gross minus discount in INR |
| cogs | Shipped packs times historical cost in INR |
| profit | Net less cost of goods in INR |
| late | One for dispatch after two calendar days, zero otherwise |
| month_start | First day of reporting month |

## monthly

Year and Month are numeric calendar periods. State is the market territory. Distributor is dist_id. Each row covers one distributor and month. Target is planned INR. Net, Profit, Packs, Requested, Gross, Discount and Cost sum the corresponding line measures with Cost representing cogs. Orders counts distinct invoices. Delayed counts distinct late invoices. Lines counts unique items billed by invoice and line number.
