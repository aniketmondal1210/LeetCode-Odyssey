# Employees Whose Manager Left the Company

## Problem Description

Given the `Employees` table containing employee IDs, names, manager IDs (`manager_id`), and salaries, find the `employee_id`s of all employees whose:
- `salary` is **strictly less than** `30000`, and
- manager has **left the company** — meaning `manager_id` is not `NULL`, and no row with `employee_id = manager_id` exists in `Employees`.

Return the result table ordered by `employee_id` in ascending order.

### Schema

- **`Employees`**
  - `employee_id` is the primary key (unique employee ID).
  - `name` is the employee's name.
  - `manager_id` is the `employee_id` of the employee's direct manager (`NULL` if no manager).
  - `salary` is the employee's salary.

---

## Example

### Example 1
- **Input:**
  - `Employees`:
    - `(3, 'Mila', 9, 60301)`
    - `(12, 'Antonella', NULL, 31000)`
    - `(13, 'Emery', NULL, 67084)`
    - `(1, 'Kalel', 11, 21241)`
    - `(9, 'Mikaela', NULL, 50937)`
    - `(11, 'Joziah', 6, 28485)`
- **Output:**
  - `(11,)`
- **Explanation:** Employees earning less than `30000` are `1` (`Kalel`, manager `11` still exists) and `11` (`Joziah`, manager `6` is missing from `Employees`).

---
