
-- ==================================================
-- CREATE VALIDATED EMPLOYEES TABLE
-- ==================================================

CREATE TABLE IF NOT EXISTS validated_employees (

    employee_id INTEGER PRIMARY KEY
        CONSTRAINT chk_employee_id_positive
        CHECK (employee_id > 0),

    name VARCHAR(100) NOT NULL,

    age INTEGER NOT NULL
        CONSTRAINT chk_age_range
        CHECK (age BETWEEN 18 AND 65),

    salary NUMERIC(12, 2) NOT NULL
        CONSTRAINT chk_salary_range
        CHECK (salary BETWEEN 0 AND 1000000),

    department VARCHAR(50) NOT NULL
        CONSTRAINT chk_allowed_department
        CHECK (
            department IN (
                'IT',
                'HR',
                'Finance',
                'Sales'
            )
        )
);
