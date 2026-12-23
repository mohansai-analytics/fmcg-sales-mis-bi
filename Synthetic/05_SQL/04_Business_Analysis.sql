-- Compare each calendar month against last month and the prior year.
WITH a AS (SELECT month_start,sum(net) revenue,sum(profit) gp,count(DISTINCT invoice) orders FROM sales GROUP BY month_start),
b AS (SELECT *,lag(revenue) OVER (ORDER BY month_start) pm,lag(revenue,12) OVER (ORDER BY month_start) py FROM a)
SELECT *,round(revenue/orders,2) aov,round(100*gp/nullif(revenue,0),2) margin_pct,round(100*(revenue/pm-1),2) mom_pct,round(100*(revenue/py-1),2) yoy_pct FROM b ORDER BY month_start;
SELECT date_trunc('quarter',invoice_date) AS quarter_start,state,sum(gross) gross,sum(discount) discounts,sum(net) net,sum(profit) profit FROM sales GROUP BY 1,2 ORDER BY 1,2;
SELECT p.category,p.product,sum(packs) packs,sum(net) revenue,sum(profit) gp,dense_rank() OVER(PARTITION BY p.category ORDER BY sum(net) DESC) AS category_rank FROM sales s INNER JOIN product p USING(sku) GROUP BY 1,2 ORDER BY 1,6;
-- Rank outlets within reps, excluding those with only one order.
SELECT r.rep_name,o.outlet,o.channel,sum(s.net) sales,rank() OVER(PARTITION BY r.rep_id ORDER BY sum(s.net) DESC) AS position FROM sales s JOIN rep r USING(rep_id) JOIN outlet o USING(outlet_id) GROUP BY r.rep_id,o.outlet_id HAVING count(DISTINCT invoice)>1 ORDER BY 1,5;
SELECT hub,count(DISTINCT invoice) AS orders,count(DISTINCT CASE WHEN late=1 THEN invoice END) delayed,round(100.0*sum(packs)/sum(requested),2) fill_pct FROM warehouse JOIN sales USING(warehouse_id) GROUP BY hub ORDER BY delayed DESC;
SELECT state,sum(net) net FROM sales GROUP BY state HAVING sum(net)>(SELECT avg(v) FROM (SELECT sum(net) v FROM sales GROUP BY state) a);
