# Array Transformation After K Steps

## Problem Description

Given an integer array `nums` of length `n` and an integer `k`, start with `updated` as a copy of `nums`. In each of the `k` steps, compute `updated` simultaneously using only the values from the current array `nums`:
- If `i > 0` and `nums[i] > nums[i - 1]`, increment `updated[i]` by `1`.
- If `i < n - 1` and `nums[i] <= nums[i + 1]`, decrement `updated[i]` by `1`.

Both rules are independent and cumulative for index `i` (so if both hold, `updated[i]` changes by `(+1) + (-1) = 0`). After each step, set `nums = updated` and proceed to the next step.

Return `nums` after `k` steps.

---

## Examples

### Example 1
- **Input:** `nums = [3, 1, 2, 4, 2]`, `k = 1`
- **Output:** `[3, 0, 2, 5, 2]`
- **Explanation (Step 1):**
  - `i = 0` (`3`): no left neighbor; `3 <= 1` is false $\rightarrow$ change `0` $\rightarrow$ `3`.
  - `i = 1` (`1`): `1 > 3` is false; `1 <= 2` is true $\rightarrow$ change `-1` $\rightarrow$ `0`.
  - `i = 2` (`2`): `2 > 1` is true; `2 <= 4` is true $\rightarrow$ change `+1 - 1 = 0` $\rightarrow$ `2`.
  - `i = 3` (`4`): `4 > 2` is true; `4 <= 2` is false $\rightarrow$ change `+1` $\rightarrow$ `5`.
  - `i = 4` (`2`): `2 > 4` is false; no right neighbor $\rightarrow$ change `0` $\rightarrow$ `2`.

### Example 2
- **Input:** `nums = [1, 1, 2, 2]`, `k = 2`
- **Output:** `[-1, -1, 2, 2]`
- **Explanation:**
  - **After Step 1:** `[0, 0, 2, 2]`.
  - **After Step 2:** `[-1, -1, 2, 2]`.

---

## Constraints

- $2 \le n = \text{nums.length} \le 100$
- $1 \le \text{nums}[i] \le 100$
- $1 \le k \le 100$

---
