# Sales measures

## Gross sales

```dax
Gross sales = SUM('Sales'[gross])
```

## Discounts

```dax
Discounts = SUM('Sales'[discount])
```

## Net sales

```dax
Net sales = SUM('Sales'[net])
```

## Cost of goods

```dax
Cost of goods = SUM('Sales'[cogs])
```

## Gross profit

```dax
Gross profit = [Net sales]-[Cost of goods]
```

## Orders

```dax
Orders = DISTINCTCOUNT('Sales'[order_id])
```

## Units shipped

```dax
Units shipped = SUM('Sales'[packs])
```

## Units requested

```dax
Units requested = SUM('Sales'[requested])
```

## Delayed orders

```dax
Delayed orders = COALESCE(CALCULATE([Orders],'Sales'[late]=1),0)
```

## Average order

```dax
Average order = DIVIDE([Net sales],[Orders])
```

## Sales plan

```dax
Sales plan = VAR Eligible = NOT (ISFILTERED('Product') || ISFILTERED('Warehouse') || ISFILTERED('Representative') || ISFILTERED('Outlet') || ISFILTERED('Sales'))
VAR FullMonths = COUNTROWS('Dates') = SUMX(VALUES('Dates'[month_start]),DAY(EOMONTH('Dates'[month_start],0)))
RETURN IF(Eligible && FullMonths,SUM('Plan'[target_inr]))
```

## Gap to plan

```dax
Gap to plan = IF(NOT ISBLANK([Sales plan]),COALESCE([Net sales],0)-[Sales plan])
```

## Margin

```dax
Margin = DIVIDE([Gross profit],[Net sales])
```

## Discount rate

```dax
Discount rate = DIVIDE([Discounts],[Gross sales])
```

## Fill rate

```dax
Fill rate = DIVIDE([Units shipped],[Units requested])
```

## On time

```dax
On time = DIVIDE([Orders]-[Delayed orders],[Orders])
```

## Attainment

```dax
Attainment = DIVIDE(COALESCE([Net sales],0),[Sales plan])
```

## Prior year

```dax
Prior year = CALCULATE([Net sales],DATEADD('Dates'[day_id],-1,YEAR))
```

## YoY growth

```dax
YoY growth = DIVIDE([Net sales]-[Prior year],[Prior year])
```

## Prior month

```dax
Prior month = CALCULATE([Net sales],DATEADD('Dates'[day_id],-1,MONTH))
```

## MoM growth

```dax
MoM growth = DIVIDE([Net sales]-[Prior month],[Prior month])
```

