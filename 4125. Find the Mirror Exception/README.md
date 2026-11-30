# Mirror Exception in an Array

## Problem Description

Given an integer array `nums`, an integer `x` in `nums` is called a **Mirror Exception** if reversing its decimal digits (ignoring leading zeros) produces an integer that does not exist in `nums`.

Return the value of the Mirror Exception, or `-1` if no such integer exists. It is guaranteed that at most one distinct value in `nums` is a Mirror Exception, even if it appears multiple times.

---

## Examples

### Example 1
- **Input:** `nums = [19, 18, 18, 18, 91]`
- **Output:** `18`
- **Explanation:**
  - The distinct integers in `nums` are `18`, `19`, and `91`.
  - Reversing `19` gives `91` (present in `nums`).
  - Reversing `91` gives `19` (present in `nums`).
  - Reversing `18` gives `81` (not present in `nums`).
  - Therefore, `18` is the Mirror Exception.

### Example 2
- **Input:** `nums = [7]`
- **Output:** `-1`
- **Explanation:** Reversing `7` gives `7`, which is already in `nums`, so no Mirror Exception exists.

---

## Constraints

- $1 \le \text{nums.length} \le 100$
- $1 \le \text{nums}[i] \le 100$
- At most one distinct value in `nums` is a Mirror Exception.

---
