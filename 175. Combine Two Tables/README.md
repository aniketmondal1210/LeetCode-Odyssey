# Combine Two Tables

## Problem Description

Given two tables, `Person` and `Address`, report the `firstName`, `lastName`, `city`, and `state` of each person in the `Person` table. If a person's `personId` has no matching row in `Address`, return `NULL` for `city` and `state`.

Return the result table in any order.

### Schema

- **`Person`**
  - `personId` is the primary key.
  - `lastName` is the person's last name.
  - `firstName` is the person's first name.

- **`Address`**
  - `addressId` is the primary key.
  - `personId` is the foreign/reference key to `Person(personId)`.
  - `city` is the city name.
  - `state` is the state name.

---

## Example

### Example 1
- **Input:**
  - `Person`: `(1, 'Wang', 'Allen')`, `(2, 'Alice', 'Bob')`
  - `Address`: `(1, 2, 'New York City', 'New York')`, `(2, 3, 'Leetcode', 'California')`
- **Output:**
  - `('Allen', 'Wang', NULL, NULL)`
  - `('Bob', 'Alice', 'New York City', 'New York')`
- **Explanation:** `personId = 1` (`Allen Wang`) has no address in `Address`, so `city` and `state` are `NULL`. `personId = 2` (`Bob Alice`) matches `addressId = 1`. Unmatched `personId = 3` in `Address` is excluded because all rows from `Person` must be preserved.

---
