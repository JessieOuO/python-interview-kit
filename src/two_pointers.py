# 1. Two Sum
# https://leetcode.com/problems/two-sum/description/

def two_pointer(nums: list[int], target: int) -> list[int] | None:
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1
    return None
