from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        a = Counter(s)
        sorted_freq = sorted(a.values())
        if len(a) <= k:
            return 0
        return sum(sorted_freq[:-k])
