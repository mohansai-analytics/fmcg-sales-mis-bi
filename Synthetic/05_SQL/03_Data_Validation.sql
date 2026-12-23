-- Expect 80000 lines, 29647 orders, 182315676.80 net and 47241205.28 profit.
SELECT count(*) AS lines,count(DISTINCT order_id) AS orders,sum(net) AS net,sum(profit) AS profit FROM sales;
-- The next three checks should return no rows.
SELECT invoice FROM sales GROUP BY invoice HAVING count(DISTINCT (order_id,invoice_date,dispatch_date,outlet_id))>1;
SELECT order_id FROM sales GROUP BY order_id HAVING count(DISTINCT invoice)>1;
SELECT invoice,line_no FROM sales s JOIN product p USING(sku) JOIN territory t USING(geo_id) WHERE s.product<>p.product OR s.state<>t.state;
