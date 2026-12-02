class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        result = pow(26, k, MOD) * pow(25, n - k, MOD) % MOD
        return result
