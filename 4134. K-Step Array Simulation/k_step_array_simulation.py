class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        for j in range(k):
            updated = nums[:]
            for i in range(len(nums)):
                change = 0
                if i > 0 and nums[i] > nums[i - 1]:
                    change += 1
                if i < len(nums) - 1 and nums[i] <= nums[i + 1]:
                    change -= 1
                updated[i] = nums[i] + change
            nums = updated
        return nums
