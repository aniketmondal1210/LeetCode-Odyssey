# Replace Elements in an Array

## Problem Description

You are given a 0-indexed array `nums` of `n` distinct positive integers and a list of `m` operations, where the $i$-th operation `[old_val, new_val]` replaces `old_val` with `new_val` in `nums`.

At the moment operation $i$ is applied:
- `old_val` is guaranteed to exist in `nums`.
- `new_val` is guaranteed not to exist in `nums`.

Return the array after applying all `m` operations in order.

---

## Examples

### Example 1
- **Input:** `nums = [1, 2, 4, 6]`, `operations = [[1, 3], [4, 7], [6, 1]]`
- **Output:** `[3, 2, 7, 1]`
- **Explanation:**
  - Replace `1` with `3` $\rightarrow$ `[3, 2, 4, 6]`.
  - Replace `4` with `7` $\rightarrow$ `[3, 2, 7, 6]`.
  - Replace `6` with `1` $\rightarrow$ `[3, 2, 7, 1]`.

### Example 2
- **Input:** `nums = [1, 2]`, `operations = [[1, 3], [2, 1], [3, 2]]`
- **Output:** `[2, 1]`
- **Explanation:**
  - Replace `1` with `3` $\rightarrow$ `[3, 2]`.
  - Replace `2` with `1` $\rightarrow$ `[3, 1]`.
  - Replace `3` with `2` $\rightarrow$ `[2, 1]`.

---

## Constraints

- $n = \text{nums.length}$, $m = \text{operations.length}$
- $1 \le n, m \le 10^5$
- All values in `nums` are distinct.
- $1 \le \text{nums}[i], \text{operations}[i][0], \text{operations}[i][1] \le 10^6$

---
