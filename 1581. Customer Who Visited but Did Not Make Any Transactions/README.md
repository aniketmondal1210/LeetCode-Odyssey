# Customer Who Visited but Did Not Make Any Transactions

## Problem Description

Given two tables, `Visits` and `Transactions`, find the `customer_id` of users who visited the mall **without making any transactions**, along with the total number of such visits (`count_no_trans`).

Return the result table in any order.

### Schema

- **`Visits`**
  - `visit_id` contains unique values (primary key).
  - `customer_id` is the ID of the customer who visited the mall.

- **`Transactions`**
  - `transaction_id` contains unique values (primary key).
  - `visit_id` references a visit in `Visits` during which the transaction occurred.
  - `amount` is the transaction amount.

---

## Example

### Example 1
- **Input:**
  - `Visits`: `(1, 23)`, `(2, 9)`, `(4, 30)`, `(5, 54)`, `(6, 96)`, `(7, 54)`, `(8, 54)`
  - `Transactions`: `(2, 5, 310)`, `(3, 5, 300)`, `(9, 5, 200)`, `(12, 1, 910)`, `(13, 2, 970)`
- **Output:**
  - `(54, 2)`
  - `(30, 1)`
  - `(96, 1)`
- **Explanation:**
  - Customer `23` (visit `1`) and customer `9` (visit `2`) both made transactions during their visits.
  - Customer `30` (visit `4`) and customer `96` (visit `6`) each had `1` visit with no matching transaction.
  - Customer `54` had `3` visits: visit `5` had 3 transactions, while visits `7` and `8` had no transactions, giving `count_no_trans = 2`.

---
