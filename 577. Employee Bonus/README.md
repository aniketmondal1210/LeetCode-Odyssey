# Employee Bonus

## Problem Description

Given two tables, `Employee` and `Bonus`, report the `name` and `bonus` of each employee who satisfies **either** of the following conditions:
- The employee has a `bonus` less than `1000`.
- The employee did not receive any bonus (no matching record in `Bonus`).

Return the result table in any order.

### Schema

- **`Employee`**
  - `empId` contains unique values (primary key).
  - `name` is the employee's name.
  - `supervisor` is the ID of the employee's manager.
  - `salary` is the employee's salary.

- **`Bonus`**
  - `empId` contains unique values (primary key) and is a foreign key referencing `Employee(empId)`.
  - `bonus` is the bonus amount awarded to the employee.

---

## Example

### Example 1
- **Input:**
  - `Employee`: `(3, 'Brad', NULL, 4000)`, `(1, 'John', 3, 1000)`, `(2, 'Dan', 3, 2000)`, `(4, 'Thomas', 3, 4000)`
  - `Bonus`: `(2, 500)`, `(4, 2000)`
- **Output:**
  - `('Brad', NULL)`
  - `('John', NULL)`
  - `('Dan', 500)`
- **Explanation:**
  - `Brad` (`empId = 3`) and `John` (`empId = 1`) have no matching record in `Bonus`, so their `bonus` is `NULL`.
  - `Dan` (`empId = 2`) has a bonus of `500` (less than `1000`).
  - `Thomas` (`empId = 4`) has a bonus of `2000` (not less than `1000`), so he is excluded.

---
