# Employees Earning More Than Their Managers

## Problem Description

Given an `Employee` table where each row represents an employee with a unique `id`, `name`, `salary`, and optional `managerId` referencing another row's `id` in the same table, find all employees who earn strictly more (`salary > manager.salary`) than their direct manager.

Return the result table with column alias `Employee` in any order.

### Schema

- **`Employee`**
  - `id` is the primary key.
  - `name` is the employee's name.
  - `salary` is the employee's salary.
  - `managerId` is the `id` of the employee's manager (may be `NULL` for top-level employees).

---

## Example

### Example 1
- **Input:**
  - `Employee`: `(1, 'Joe', 70000, 3)`, `(2, 'Henry', 80000, 4)`, `(3, 'Sam', 60000, NULL)`, `(4, 'Max', 90000, NULL)`
- **Output:**
  - `Employee = 'Joe'`
- **Explanation:**
  - `Joe` (salary `70000`) reports to `Sam` (salary `60000`); `70000 > 60000`, so `Joe` qualifies.
  - `Henry` (salary `80000`) reports to `Max` (salary `90000`); `80000 < 90000`, so `Henry` does not qualify.
  - `Sam` and `Max` have no managers (`managerId IS NULL`).

---
