# Maximum Product of Three Elements After One Replacement

## Problem Description

Given an integer array `nums` of length `n` ($n \ge 3$), you must replace **exactly one** element in `nums` with any integer value in the range $[-10^5, 10^5]$ inclusive.

After this single replacement, return the maximum possible product of any three elements at distinct indices in the modified array.

---

## Examples

### Example 1
- **Input:** `nums = [-5, 7, 0]`
- **Output:** `3500000`
- **Explanation:** Replacing `0` with $-10^5$ gives `[-5, 7, -100000]`. The product $(-5) \times 7 \times (-100000) = 3500000$.

### Example 2
- **Input:** `nums = [-4, -2, -1, -3]`
- **Output:** `1200000`
- **Explanation:** Keeping `-4` and `-3` and replacing another element with $10^5$ gives product $(-4) \times (-3) \times 100000 = 1200000$.

### Example 3
- **Input:** `nums = [0, 10, 0]`
- **Output:** `0`
- **Explanation:** Even after replacing one element, at least one `0` remains in the array, so any three-element product containing a `0` is `0` (and no three-element product is positive).

---

## Constraints

- $3 \le \text{nums.length} \le 10^5$
- $-10^5 \le \text{nums}[i] \le 10^5$

---
