# Replace Employee ID With The Unique Identifier

## Problem Description

Given two tables, `Employees` and `EmployeeUNI`, report the `unique_id` and `name` of every employee in the `Employees` table. If an employee's `id` does not appear in `EmployeeUNI`, display `NULL` for `unique_id`.

Return the result table in any order.

### Schema

- **`Employees`**
  - `id` is the primary key.
  - `name` is the employee's name.

- **`EmployeeUNI`**
  - `(id, unique_id)` is the composite primary key.
  - `id` references an employee's ID, and `unique_id` is their corresponding unique identifier.

---

## Example

### Example 1
- **Input:**
  - `Employees`: `(1, 'Alice')`, `(7, 'Bob')`, `(11, 'Meir')`, `(90, 'Winston')`, `(3, 'Jonathan')`
  - `EmployeeUNI`: `(3, 1)`, `(11, 2)`, `(90, 3)`
- **Output:**
  - `(NULL, 'Alice')`
  - `(NULL, 'Bob')`
  - `(2, 'Meir')`
  - `(3, 'Winston')`
  - `(1, 'Jonathan')`
- **Explanation:** `Alice` (`id = 1`) and `Bob` (`id = 7`) have no matching row in `EmployeeUNI`, so their `unique_id` is `NULL`. `Meir`, `Winston`, and `Jonathan` map to unique IDs `2`, `3`, and `1` respectively.

---
