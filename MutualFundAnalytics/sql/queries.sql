SELECT * FROM scheme_performance;

SELECT scheme_name, return_5yr_pct
FROM scheme_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;

SELECT AVG(return_5yr_pct)
FROM scheme_performance;

SELECT category, AVG(return_5yr_pct)
FROM scheme_performance
GROUP BY category;