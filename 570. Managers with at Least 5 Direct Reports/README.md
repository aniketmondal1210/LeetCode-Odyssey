# Managers with at Least 5 Direct Reports

## Problem Description

Given the `Employee` table containing employee IDs, names, departments, and manager IDs (`managerId`), find the names of all **managers** who have **at least 5 direct reports** (i.e., at least 5 employees whose `managerId` equals the manager's `id`).

Return the result table in any order.

### Schema

- **`Employee`**
  - `id` is the primary key (unique employee ID).
  - `name` is the employee's name.
  - `department` is the employee's department.
  - `managerId` is the `id` of the employee's direct manager (`NULL` if no manager; no employee manages themselves).

---

## Example

### Example 1
- **Input:**
  - `Employee`:
    - `(101, 'John', 'A', NULL)`
    - `(102, 'Dan', 'A', 101)`
    - `(103, 'James', 'A', 101)`
    - `(104, 'Amy', 'A', 101)`
    - `(105, 'Anne', 'A', 101)`
    - `(106, 'Ron', 'B', 101)`
- **Output:**
  - `('John',)`
- **Explanation:** `John` (`id = 101`) has `5` direct reports (`Dan`, `James`, `Amy`, `Anne`, `Ron`), meeting the threshold of at least `5`.

---
