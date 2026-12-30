class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        
        left = 0
        right = len(nums) - 1

        while left < right:

            m = (left + right) // 2

            if (m % 2 == 1 and nums[m-1] == nums[m]) or (m % 2 == 0 and nums[m] == nums[m+1]):
                left = m + 1
            else:
                right = m
        return nums[left]