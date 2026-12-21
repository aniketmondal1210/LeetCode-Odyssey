# The Number of Employees Which Report to Each Employee

## Problem Description

Given the `Employees` table containing each employee's ID, name, manager ID (`reports_to`), and age, identify all **managers**—defined as employees who have at least `1` other employee reporting directly to them.

Return a result table containing:
- `employee_id`: the manager's ID
- `name`: the manager's name
- `reports_count`: the number of employees reporting directly to this manager
- `average_age`: the average age of those direct reports, rounded to the nearest integer

Order the result table by `employee_id` in ascending order.

### Schema

- **`Employees`**
  - `employee_id` is the column with unique values (primary key).
  - `name` is the employee's name.
  - `reports_to` is the `employee_id` of the employee's direct manager (`NULL` if they do not report to anyone).
  - `age` is the employee's age.

---

## Examples

### Example 1
- **Input:**
  - `Employees`:
    - `(9, 'Hercy', NULL, 43)`
    - `(6, 'Alice', 9, 41)`
    - `(4, 'Bob', 9, 36)`
    - `(2, 'Winston', NULL, 37)`
- **Output:**
  - `(9, 'Hercy', 2, 39)`
- **Explanation:** `Hercy` (`employee_id = 9`) has `2` direct reports (`Alice` and `Bob`). Their average age is $\frac{41 + 36}{2} = 38.5$, which rounds to `39`.

### Example 2
- **Input:**
  - `Employees`:
    - `(1, 'Michael', NULL, 45)`
    - `(2, 'Alice', 1, 38)`
    - `(3, 'Bob', 1, 42)`
    - `(4, 'Charlie', 2, 34)`
    - `(5, 'David', 2, 40)`
    - `(6, 'Eve', 3, 37)`
    - `(7, 'Frank', NULL, 50)`
    - `(8, 'Grace', NULL, 48)`
- **Output:**
  - `(1, 'Michael', 2, 40)`
  - `(2, 'Alice', 2, 37)`
  - `(3, 'Bob', 1, 37)`
- **Explanation:**
  - `Michael` manages `Alice` (38) and `Bob` (42) $\rightarrow$ count `2`, avg age `40`.
  - `Alice` manages `Charlie` (34) and `David` (40) $\rightarrow$ count `2`, avg age `37`.
  - `Bob` manages `Eve` (37) $\rightarrow$ count `1`, avg age `37`.

---
