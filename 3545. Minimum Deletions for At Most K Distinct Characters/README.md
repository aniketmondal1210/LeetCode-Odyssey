# Minimum Deletions to At Most K Distinct Characters

## Problem Description

Given a string `s` consisting of lowercase English letters (`'a'`–`'z'`) and an integer `k`, delete some (possibly none) characters from `s` so that the number of distinct characters in the resulting string is at most `k`.

Return the minimum number of deletions required.

---

## Examples

### Example 1
- **Input:** `s = "abc"`, `k = 2`
- **Output:** `1`
- **Explanation:** `s` has `3` distinct characters (`'a'`, `'b'`, `'c'`), each with frequency `1`. Removing all occurrences of one character (for example, `'c'`) leaves `2` distinct characters with `1` deletion.

### Example 2
- **Input:** `s = "aabb"`, `k = 2`
- **Output:** `0`
- **Explanation:** `s` already has `2` distinct characters (`'a'` and `'b'`), so `0` deletions are needed.

### Example 3
- **Input:** `s = "yyyzz"`, `k = 1`
- **Output:** `2`
- **Explanation:** Removing all `'z'` characters (frequency `2`) leaves only `'y'`.

---

## Constraints

- $1 \le \vert{}s\vert{} \le 16$
- $1 \le k \le 16$
- `s` consists only of lowercase English letters.

---
