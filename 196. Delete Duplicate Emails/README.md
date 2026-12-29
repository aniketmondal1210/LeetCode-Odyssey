# Delete Duplicate Emails

## Problem Description

Given the `Person` table containing unique `id`s and lowercase `email` addresses, delete all duplicate email rows in place so that only the row with the **smallest `id`** remains for each unique email.

- **SQL:** Execute a `DELETE` statement (not a `SELECT`).
- **Final order:** Does not matter.

### Schema

- **`Person`**
  - `id` is the primary key (unique integer).
  - `email` is a lowercase email string.

---

## Example

### Example 1
- **Input:**
  - `Person`:
    - `(1, 'john@example.com')`
    - `(2, 'bob@example.com')`
    - `(3, 'john@example.com')`
- **Output:**
  - `Person`:
    - `(1, 'john@example.com')`
    - `(2, 'bob@example.com')`
- **Explanation:** `'john@example.com'` appears at `id = 1` and `id = 3`; the row with `id = 3` is deleted.

---
