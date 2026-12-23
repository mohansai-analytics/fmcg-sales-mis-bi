# MIS portfolio architecture

Each repository owns its raw inputs, canonical dimensions, accepted facts, transformation rules, reporting workbook, PostgreSQL scripts, semantic model and test evidence. All observations are synthetic. Monetary amounts use INR. Rates use summed numerators and denominators. Show unavailable rates for zero denominators.

| Repository | Primary events and keys | Shared reporting dimensions | Control and decision |
|---|---|---|---|
| fmcg-sales-mis-bi | Invoice + line, one order per invoice. Separate distributor-month plan | Invoice date, geography, outlet, distributor, rep, SKU, dispatch centre | Bridge gross to net and cost. Separate order delays from short shipments. Review target gaps by territory. |
| hr-workforce-mis | Employee-day attendance, leave request, employee-month payroll and month-end employee snapshot | Employee, department, location, day | Reconcile opening workforce plus hires less exits with closing headcount. Compute exits over mean opening and closing staff. Exclude nonworking days from attendance. |
| retail-sales-profitability | Receipt + line, linked return events, store-month plan | Store, SKU, customer segment, region, date | Cap cumulative returned units at sold quantity. Reverse original cost and selling price. Compare cohort return rates separately from posting-month margin. |
| inventory-supply-chain-mis | Warehouse-SKU-day balances, signed movement ID, PO line, receipt and dispatch events | Warehouse, supplier, product, lot, date | Opening plus signed movements equals closing. Never add daily balances across time. Age residual lots by receipt date. Measure delivery against promised dates. |
| financial-operational-mis | Journal line, department-account-month budget, operating unit-month targets and outputs | Account, department, calendar, operating unit | Reconcile debit and credit totals per journal. Compare actual to budget at common grain with separate favourable sign for expenses. Measure cost per completed unit. |

## Distribution and review
Use one-way dimension filters. Prevent a plan from repeating on transaction lines. Keep source files separate from corrected data and document corrections by key. Each release must identify its observation window, source totals, independent result checks, desktop test status and Git commit. A repository's initial commit only establishes its location. Publish a dataset and its workbook together after validating the same snapshot. Do not infer a software test from a design document.
