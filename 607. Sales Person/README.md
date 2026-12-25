# Sales Person

## Problem Description

Given three tables—`SalesPerson`, `Company`, and `Orders`—find the names of all salespersons who have **no orders** associated with the company named `"RED"`.

Return the result table in any order.

### Schema

- **`SalesPerson`**
  - `sales_id` is the primary key.
  - `name`, `salary`, `commission_rate`, and `hire_date` describe each salesperson.

- **`Company`**
  - `com_id` is the primary key.
  - `name` and `city` describe each company.

- **`Orders`**
  - `order_id` is the primary key.
  - `com_id` references `Company(com_id)`.
  - `sales_id` references `SalesPerson(sales_id)`.
  - `order_date` and `amount` describe each order.

---

## Example

### Example 1
- **Input:**
  - `SalesPerson`: `(1, 'John')`, `(2, 'Amy')`, `(3, 'Mark')`, `(4, 'Pam')`, `(5, 'Alex')`
  - `Company`: `(1, 'RED')`, `(2, 'ORANGE')`, `(3, 'YELLOW')`, `(4, 'GREEN')`
  - `Orders`: `(1, com_id=3, sales_id=4)`, `(2, com_id=4, sales_id=5)`, `(3, com_id=1, sales_id=1)`, `(4, com_id=1, sales_id=4)`
- **Output:**
  - `('Amy',)`, `('Mark',)`, `('Alex',)`
- **Explanation:** Orders `3` and `4` are for company `RED` (`com_id = 1`) and belong to `John` (`sales_id = 1`) and `Pam` (`sales_id = 4`). The remaining salespersons—`Amy`, `Mark`, and `Alex`—have no orders for `RED`.

---
