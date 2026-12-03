from collections import Counter
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        a = Counter(nums)
        result = []
        while a:
            distinct_sorted = sorted(a.keys())
            for i in distinct_sorted:
                result.append(i)
                a[i] -= 1
                if a[i] == 0:
                    del a[i]
        return result
