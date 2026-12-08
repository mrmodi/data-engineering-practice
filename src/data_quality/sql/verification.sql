SELECT
    employee_id,
    name,
    age,
    salary,
    department
FROM validated_employees
ORDER BY employee_id;

SELECT
    COUNT(*) AS total_inserted_records
FROM validated_employees;

SELECT
    employee_id,
    COUNT(*) AS occurrence_count
FROM validated_employees
GROUP BY employee_id
HAVING COUNT(*) > 1;

SELECT *
FROM validated_employees
WHERE employee_id IS NULL
    OR name IS NULL
    OR age IS NULL
    OR salary IS NULL
    OR department IS NULL;

SELECT *
FROM validated_employees
WHERE employee_id <= 0
    OR age NOT BETWEEN 18 AND 65
    OR salary NOT BETWEEN 0 AND 1000000;

SELECT *
FROM validated_employees
WHERE department NOT IN (
    'IT',
    'HR',
    'Finance',
    'Sales'
);


SELECT
    department,
    COUNT(*) AS total_employees,
    SUM(salary) AS total_salary,
    ROUND(AVG(salary), 2) AS average_salary
FROM validated_employees
GROUP BY department
ORDER BY total_salary DESC;