SELECT period FROM observations GROUP BY period HAVING count(*)<>3;
SELECT count(*) AS rows_loaded FROM observations;
SELECT count(*) AS empty_values FROM indicators WHERE indicator IS NULL;
SELECT period,indicator FROM indicators ORDER BY period DESC LIMIT 1;
