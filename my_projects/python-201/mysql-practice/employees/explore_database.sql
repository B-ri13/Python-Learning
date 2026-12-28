-- Employees Database
-- Exploring tables, records, and relationships

-- USE employees;


-- Display all tables
-- SHOW TABLES;
SHOW TABLES FROM employees;

-- Display the structure of the employees table
DESCRIBE employees.employees;


-- Display the first 20 employees
SELECT * FROM employees.employees
LIMIT 20;


-- Display all departments
SELECT * FROM employees.departments;


-- Display employee salaries
SELECT * FROM employees.salaries
LIMIT 20;


-- Display employee job titles
SELECT * FROM employees.titles
LIMIT 20;


-- Display department assignments
SELECT * FROM employees.dept_emp
LIMIT 20;

-- Display department managers
SELECT * FROM employees.dept_manager;


-- Assignment: Count all employees
SELECT COUNT(emp_no) FROM employees.employees;