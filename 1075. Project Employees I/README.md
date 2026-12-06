# Project Employees I

## Problem Description

Given two tables, `Project` and `Employee`, report the average `experience_years` of all employees assigned to each `project_id`, rounded to `2` decimal places.

Return the resulting rows in any order.

### Schema

- **`Project`**
  - `(project_id, employee_id)` is the primary key.
  - `employee_id` is a foreign key referencing `Employee(employee_id)`.
  - Each row indicates that `employee_id` works on `project_id`.

- **`Employee`**
  - `employee_id` is the primary key.
  - `name` is the employee's name.
  - `experience_years` is a non-null integer representing years of experience.

---

## Example

### Example 1
- **Input:**
  - `Project`: `(1, 1)`, `(1, 2)`, `(1, 3)`, `(2, 1)`, `(2, 4)`
  - `Employee`: `(1, 'Khaled', 3)`, `(2, 'Ali', 2)`, `(3, 'John', 1)`, `(4, 'Doe', 2)`
- **Output:**
  - `project_id = 1`, `average_years = 2.00` (from `(3 + 2 + 1) / 3 = 2.00`)
  - `project_id = 2`, `average_years = 2.50` (from `(3 + 2) / 2 = 2.50`)

---
