import pytest
from two_pointers import two_pointer, two_pointer_sorted

# Hash Map 解法測試（適用於未排序陣列）
hash_test_cases = [
    ([2,7,11,15], 9, [0,1]),
    ([3,2,4], 6, [1,2]),
    ([3,3], 6, [0,1]),
    ([1,2,3], 100, None)
]

@pytest.mark.parametrize("nums, target, expected", hash_test_cases)
def test_two_sum_hash(nums, target, expected):
    """測試 Hash Map 解法（LeetCode 1）"""
    assert two_pointer(nums, target) == expected


# Two Pointers 解法測試（僅適用於已排序陣列）
sorted_test_cases = [
    ([1,2,3,4,6], 7, [0,4]),
    ([2,7,11,15], 9, [0,1]),
    ([1,2,3], 100, None),
    ([-1,0], -1, [0,1]),
]

@pytest.mark.parametrize("nums, target, expected", sorted_test_cases)
def test_two_sum_sorted(nums, target, expected):
    """測試 Two Pointers 解法（LeetCode 167）"""
    assert two_pointer_sorted(nums, target) == expected
