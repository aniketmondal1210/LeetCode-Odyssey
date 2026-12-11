# Decrypt Message

## Problem Description

Given a string `s` representing an encrypted message made of space-separated tokens, each token has the form `<word>#<key>`, where:
- `<word>` is a non-empty string of lowercase English letters (`'a'`–`'z'`).
- `'#'` separates the word from its encryption key.
- `<key>` is a positive integer in the range $[1, 10^9]$ without leading zeros.

To decrypt a token, shift each letter of `<word>` backward by `key` positions modulo `26` (wrapping around so `'a'` shifted backward by `1` becomes `'z'`). Return the decrypted words in their original order, separated by single spaces, without the `'#'` and keys.

---

## Examples

### Example 1
- **Input:** `s = "abc#1"`
- **Output:** `"zab"`
- **Explanation:** Shifting `'a'`, `'b'`, `'c'` backward by `1` gives `'z'`, `'a'`, `'b'`.

### Example 2
- **Input:** `s = "az#2 bcd#27"`
- **Output:** `"yx abc"`
- **Explanation:**
  - `"az#2"` shifts each letter backward by $2 \bmod 26 = 2$: `'a'` $\rightarrow$ `'y'`, `'z'` $\rightarrow$ `'x'`.
  - `"bcd#27"` shifts each letter backward by $27 \bmod 26 = 1$: `'b'` $\rightarrow$ `'a'`, `'c'` $\rightarrow$ `'b'`, `'d'` $\rightarrow$ `'c'`.

---

## Constraints

- $1 \le \vert{}s\vert{} \le 10^5$
- `s` consists of lowercase English letters, `'#'`, digits (`'0'`–`'9'`), and single spaces `' '` (no leading or trailing spaces).
- Each token has one or more lowercase letters followed by `'#'` and an integer in $[1, 10^9]$ without leading zeros.

---
