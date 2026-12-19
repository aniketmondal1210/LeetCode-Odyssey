# Top Travellers

## Problem Description

Given two tables, `Users` and `Rides`, report the total distance traveled (`travelled_distance`) by each user.

Order the result table by:
1. `travelled_distance` in **descending** order.
2. `name` in **ascending** order (to break ties).

Users who did not take any rides must still appear in the output with a `travelled_distance` of `0`.

### Schema

- **`Users`**
  - `id` contains unique values (primary key).
  - `name` is the user's name (not guaranteed to be unique).

- **`Rides`**
  - `id` contains unique values (primary key).
  - `user_id` references a user's `id` in `Users`.
  - `distance` is the distance traveled during that ride.

---

## Example

### Example 1
- **Input:**
  - `Users`: `(1, 'Alice')`, `(2, 'Bob')`, `(3, 'Alex')`, `(4, 'Donald')`, `(7, 'Lee')`, `(13, 'Jonathan')`, `(19, 'Elvis')`
  - `Rides`: `(1, 1, 120)`, `(2, 2, 317)`, `(3, 3, 222)`, `(4, 7, 100)`, `(5, 13, 312)`, `(6, 19, 50)`, `(7, 7, 120)`, `(8, 19, 400)`, `(9, 7, 230)`
- **Output:**
  - `('Elvis', 450)`
  - `('Lee', 450)`
  - `('Bob', 317)`
  - `('Jonathan', 312)`
  - `('Alex', 222)`
  - `('Alice', 120)`
  - `('Donald', 0)`
- **Explanation:**
  - `Elvis` (`50 + 400 = 450`) and `Lee` (`100 + 120 + 230 = 450`) tie at `450`. `Elvis` comes first alphabetically.
  - `Bob` (`317`), `Jonathan` (`312`), `Alex` (`222`), and `Alice` (`120`) follow in descending order.
  - `Donald` has no rides in `Rides`, so his total distance is `0`.

---
