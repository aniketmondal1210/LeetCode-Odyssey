# Duplicate Emails

## Problem Description

Given the `Person` table containing unique `id`s and non-null lowercase `email` addresses, report all duplicate email addresses (emails that appear more than once).

Return the result table in any order.

### Schema

- **`Person`**
  - `id` is the primary key (unique integer).
  - `email` is a non-null lowercase email string.

---

## Example

### Example 1
- **Input:**
  - `Person`:
    - `(1, 'a@b.com')`
    - `(2, 'c@d.com')`
    - `(3, 'a@b.com')`
- **Output:**
  - `('a@b.com',)`
- **Explanation:** `'a@b.com'` appears twice, while `'c@d.com'` appears once.

---
