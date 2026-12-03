# Repeated Distinct Removal in Ascending Order

## Problem Description

You are given an integer array `nums`. Starting with an empty array `ans`, repeat the following operation until `nums` becomes empty:
- Identify all distinct values currently present in `nums`.
- Remove **one** occurrence of each distinct value currently present in `nums`, and append those removed values to `ans` in **ascending order**.

Return the resulting array `ans`.

---

## Examples

### Example 1
- **Input:** `nums = [3, 1, 3, 2, 1, 3]`
- **Output:** `[1, 2, 3, 1, 3, 3]`
- **Explanation:**
  - **Round 1:** Distinct values are `1, 2, 3`. Removing one of each appends `[1, 2, 3]`; remaining `nums` has `[3, 1, 3]`.
  - **Round 2:** Distinct values are `1, 3`. Removing one of each appends `[1, 3]`; remaining `nums` has `[3]`.
  - **Round 3:** Distinct value is `3`. Removing one appends `[3]`; `nums` becomes empty.

### Example 2
- **Input:** `nums = [7, 7, 4, 4, 4]`
- **Output:** `[4, 7, 4, 7, 4]`
- **Explanation:**
  - **Round 1:** Distinct values are `4, 7`. Appends `[4, 7]`; remaining counts are two `4`s and one `7`.
  - **Round 2:** Distinct values are `4, 7`. Appends `[4, 7]`; remaining count is one `4`.
  - **Round 3:** Distinct value is `4`. Appends `[4]`; `nums` becomes empty.

---

## Constraints

- $1 \le \text{nums.length} \le 100$
- $1 \le \text{nums}[i] \le 100$

---
