-- Run in navodaya_mis after 02_Create_Tables.sql. Keep plan at distributor-month grain.
WITH booked AS (
 SELECT month_start, dist_id, sum(net) AS net, sum(profit) AS profit,
        count(DISTINCT order_id) AS orders,
        count(DISTINCT order_id) FILTER (WHERE late=1) AS delayed
 FROM sales GROUP BY month_start,dist_id
)
SELECT t.month_start,t.dist_id,t.target_inr,b.net,b.profit,b.orders,b.delayed
FROM targets t JOIN booked b USING (month_start,dist_id)
ORDER BY 1,2;
