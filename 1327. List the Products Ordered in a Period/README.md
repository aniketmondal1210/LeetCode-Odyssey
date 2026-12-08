# Products Ordered in a Period

## Problem Description

Given two tables, `Products` and `Orders`, find the `product_name` and total ordered `unit` count for products that have **at least `100` units** ordered during **February 2020** (`2020-02-01` to `2020-02-29`).

Return the resulting table in any order.

### Schema

- **`Products`**
  - `product_id` is the primary key.
  - `product_name` is the name of the product.
  - `product_category` is the category of the product.

- **`Orders`**
  - May contain duplicate rows.
  - `product_id` is a foreign key referencing `Products(product_id)`.
  - `order_date` is the date of the order.
  - `unit` is the number of units ordered on `order_date`.

---

## Example

### Example 1
- **Input:**
  - `Products`: `(1, 'Leetcode Solutions', 'Book')`, `(2, 'Jewels of Stringology', 'Book')`, `(3, 'HP', 'Laptop')`, `(4, 'Lenovo', 'Laptop')`, `(5, 'Leetcode Kit', 'T-shirt')`
  - `Orders` (February 2020 rows): `(1, '2020-02-05', 60)`, `(1, '2020-02-10', 70)`, `(2, '2020-02-11', 80)`, `(3, '2020-02-17', 2)`, `(3, '2020-02-24', 3)`, `(5, '2020-02-25', 50)`, `(5, '2020-02-27', 50)`
- **Output:**
  - `('Leetcode Solutions', 130)` (`60 + 70 = 130 >= 100`)
  - `('Leetcode Kit', 100)` (`50 + 50 = 100 >= 100`)
- **Explanation:** Product `2` has `80` units in February 2020 (`< 100`), product `3` has `5` units (`< 100`), and product `4` has no orders in February 2020.

---
