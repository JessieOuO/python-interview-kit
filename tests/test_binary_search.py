# 704. Binary Search
# https://leetcode.com/problems/binary-search/description/

import pytest
from binary_search import binary_search

test_cases = [
    ([-1,0,3,5,9,12], 9, 4),
    ([-1,0,3,5,9,12], 2, -1),
    ([1,2,3,4,5], 4, 3),
    ([1,2,3], 99, -1)
]

@pytest.mark.parametrize("nums, target, expected", test_cases)
def test_binary_search(nums, target, expected):
    assert binary_search(nums, target) == expected
