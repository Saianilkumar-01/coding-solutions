# Single Element in a Sorted Array

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given a sorted array consisting of only integers where every element appears exactly twice, except for one element which appears exactly once.

Return *the single element that appears only once*.

Your solution must run in `O(log n)` time and `O(1)` space.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,1,2,3,3,4,4,8,8]
Output: 2

```

 **Example 2:** 

```
Input: nums = [3,3,7,7,10,11,11]
Output: 10

```

 

 **Constraints:** 

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## Solution

**Language:** Python  
**Runtime:** 0 ms  
**Memory:** 18.9 MB  
**Submitted:** 2026-12-30T11:30:17.578Z  

```py
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        
        left = 0
        right = len(nums) - 1

        while left <= right:

            m = (left + right) // 2

            if (m % 2 == 1 and nums[m] == nums[m-1]) or (m % 2 == 0 and nums[m] == nums[m+1]):
                left = m + 1
            else:
                right = m - 1
        return nums[left]
```

---

[View on LeetCode](https://leetcode.com/problems/single-element-in-a-sorted-array/)