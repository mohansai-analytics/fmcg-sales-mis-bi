CREATE VIEW indicators AS WITH p AS (SELECT period,max(amount) filter(where series_id='MRTSSM4451USN') AS a, max(amount) filter(where series_id='MRTSSM4453USN') AS b, max(amount) filter(where series_id='MRTSSM446USN') AS c FROM observations GROUP BY period) SELECT *, a+b+c AS indicator FROM p;
SELECT s.label,s.unit,count(*) AS periods,min(amount),max(amount) FROM series s JOIN observations o USING(series_id) GROUP BY s.label,s.unit;
SELECT a.period,a.indicator,b.indicator AS previous_year,a.indicator-b.indicator AS change FROM indicators a LEFT JOIN indicators b ON b.period=a.period-interval '1 year' ORDER BY a.period DESC LIMIT 12;
WITH moves AS (SELECT period, indicator-lag(indicator) OVER(ORDER BY period) delta FROM indicators) SELECT * FROM moves WHERE delta IS NOT NULL ORDER BY abs(delta) DESC LIMIT 10;
SELECT extract(year from period) AS yr,min(indicator),max(indicator),avg(indicator) AS mean_period FROM indicators GROUP BY 1 ORDER BY 1;
