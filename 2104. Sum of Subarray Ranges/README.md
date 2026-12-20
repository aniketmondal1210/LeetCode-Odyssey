# Sum of Subarray Ranges

## Problem Description

Given an integer array `nums`, the **range** of a subarray is the difference between the largest and smallest elements in that subarray (`max(subarray) - min(subarray)`).

Return the sum of the ranges of all contiguous non-empty subarrays of `nums`.

---

## Examples

### Example 1
- **Input:** `nums = [1, 2, 3]`
- **Output:** `4`
- **Explanation:**
  - `[1]` $\rightarrow 1 - 1 = 0$
  - `[2]` $\rightarrow 2 - 2 = 0$
  - `[3]` $\rightarrow 3 - 3 = 0$
  - `[1, 2]` $\rightarrow 2 - 1 = 1$
  - `[2, 3]` $\rightarrow 3 - 2 = 1$
  - `[1, 2, 3]` $\rightarrow 3 - 1 = 2$
  - Total sum: $0 + 0 + 0 + 1 + 1 + 2 = 4$.

### Example 2
- **Input:** `nums = [1, 3, 3]`
- **Output:** `4`
- **Explanation:**
  - `[1]` $\rightarrow 0$, `[3]` $\rightarrow 0$, `[3]` $\rightarrow 0$
  - `[1, 3]` $\rightarrow 2$, `[3, 3]` $\rightarrow 0$, `[1, 3, 3]` $\rightarrow 2$
  - Total sum: $2 + 0 + 2 = 4$.

### Example 3
- **Input:** `nums = [4, -2, -3, 4, 1]`
- **Output:** `59`
- **Explanation:** Summing `max - min` across all $15$ subarrays yields `59`.

---

## Constraints

- $1 \le \text{nums.length} \le 1000$
- $-10^9 \le \text{nums}[i] \le 10^9$

**Follow-up:** Solve in $\mathcal{O}(N)$ time complexity.

---
