CREATE VIEW distributor_review AS
WITH actual AS (SELECT month_start,dist_id,sum(net) AS revenue FROM sales GROUP BY 1,2)
SELECT t.month_start,d.distributor,g.state,t.dist_id,t.target_inr,coalesce(a.revenue,0) AS net,coalesce(a.revenue,0)-t.target_inr AS gap,
CASE WHEN coalesce(a.revenue,0)<.9*t.target_inr THEN 'Review' WHEN a.revenue<t.target_inr THEN 'Monitor' ELSE 'Achieved' END AS status
FROM targets t LEFT JOIN actual a USING(month_start,dist_id) JOIN distributor d ON d.dist_id=t.dist_id JOIN territory g ON g.geo_id=t.geo_id;
SELECT status,count(*),sum(gap) FROM distributor_review GROUP BY status;
