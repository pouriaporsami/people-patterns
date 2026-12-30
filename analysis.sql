SELECT department, overtime, COUNT(*) AS employees,SUM(exited) AS exits,
       ROUND(100.0*AVG(exited),2) AS exit_pct
FROM people GROUP BY department,overtime ORDER BY department,overtime;
