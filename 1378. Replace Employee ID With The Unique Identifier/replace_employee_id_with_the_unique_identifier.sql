# Write your MySQL query statement below
SELECT 
    euni.unique_id AS unique_id,
    e.name AS name
FROM
    Employees AS e
LEFT JOIN
    EmployeeUNI AS euni
ON 
    e.id = euni.id;
