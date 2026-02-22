# 3. Longest Substring Without Repeating Characters
# https://leetcode.com/problems/longest-substring-without-repeating-characters/description/

import pytest
from sliding_window import max_subarray_sum

test_cases = [
    ([1,2,3,4,5], 2, 9),
    ([1,2,3,4,5], 3, 12),
    ([5,1,2,10], 2, 12),
]

@pytest.mark.parametrize("nums, k, expected", test_cases)
def test_max_subarray_sum(nums, k, expected):
    assert max_subarray_sum(nums, k) == expected
