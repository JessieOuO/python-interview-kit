# 1. Two Sum
# https://leetcode.com/problems/two-sum/description/
# 167. Two Sum II (Input Array Is Sorted)
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/

def two_pointer(nums: list[int], target: int) -> list[int] | None:
    """
    使用 Hash Map 解法，適用於未排序陣列
    時間複雜度: O(n)
    空間複雜度: O(n)
    """
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return None


def two_pointer_sorted(nums: list[int], target: int) -> list[int] | None:
    """
    使用 Two Pointers 解法，僅適用於已排序陣列
    時間複雜度: O(n)
    空間複雜度: O(1)
    """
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
