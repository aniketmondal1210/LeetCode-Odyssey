# Valid Strings With Distance-K Distinct Characters

## Problem Description

Given two integers `n` and `k` ($1 \le k < n$), a string `s` of length `n` consisting of lowercase English letters (`'a'`–`'z'`) is **valid** if `s[i] != s[i + k]` for every index `0 <= i < n - k`.

Return the total number of valid strings of length `n`, modulo $10^9 + 7$.

---

## Examples

### Example 1
- **Input:** `n = 3`, `k = 1`
- **Output:** `16250`
- **Explanation:**
  - `s[1] != s[0]` $\rightarrow$ `25` choices after `26` choices for `s[0]`.
  - `s[2] != s[1]` $\rightarrow$ `25` choices.
  - Total: $26 \times 25 \times 25 = 16250$.

### Example 2
- **Input:** `n = 3`, `k = 2`
- **Output:** `16900`
- **Explanation:**
  - `s[0]` has `26` choices, and `s[1]` has `26` choices (since $1 + 2 = 3 \not< 3$).
  - `s[2]` must differ from `s[0]`, giving `25` choices.
  - Total: $26 \times 26 \times 25 = 16900$.

---

## Constraints

- $2 \le n \le 10^5$
- $1 \le k < n$

---
