# Product Sales Analysis I

## Problem Description

Given two tables, `Sales` and `Product`, report the `product_name`, `year`, and `price` for each sale record in `Sales`.

Return the resulting rows in any order.

### Schema

- **`Sales`**
  - `(sale_id, year)` is the primary key.
  - `product_id` is a foreign key referencing `Product(product_id)`.
  - `quantity` is the number of units sold, and `price` is the per-unit price.

- **`Product`**
  - `product_id` is the primary key.
  - `product_name` stores the name of each product.

---

## Example

### Example 1
- **Input:**
  - `Sales`: `(1, 100, 2008, 10, 5000)`, `(2, 100, 2009, 12, 5000)`, `(7, 200, 2011, 15, 9000)`
  - `Product`: `(100, 'Nokia')`, `(200, 'Apple')`, `(300, 'Samsung')`
- **Output:**
  - `('Nokia', 2008, 5000)`
  - `('Nokia', 2009, 5000)`
  - `('Apple', 2011, 9000)`
- **Explanation:** Each row in `Sales` is matched with its corresponding `product_name` from `Product` via `product_id`, keeping `year` and `price`.

---
