class Solution:
    def findMirrorException(self, nums: List[int]) -> int:
        num_set = set(nums)
        for i in num_set:
            reversed_num = int(str(i)[::-1])
            if reversed_num not in num_set:
                return i
        return -1
