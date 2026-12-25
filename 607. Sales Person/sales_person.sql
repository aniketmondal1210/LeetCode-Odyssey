# Write your MySQL query statement below
SELECT 
    s.name
FROM 
    SalesPerson AS s
LEFT JOIN 
    Orders AS o 
ON 
    o.sales_id = s.sales_id
LEFT JOIN 
    Company AS c 
ON 
    c.com_id = o.com_id
GROUP BY 
    s.name, s.sales_id
HAVING 
    SUM(CASE WHEN c.name = 'RED' THEN 1 ELSE 0 END) = 0;
