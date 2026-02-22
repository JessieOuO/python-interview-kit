# 200. Number of Islands
# https://leetcode.com/problems/number-of-islands/description/

import pytest
import copy # deepcopy 避免原始 grid 被修改
from dfs_bfs import num_islands_by_dfs, num_islands_by_bfs

test_cases = [
    (
        [
            ["1","1","0"],
            ["0","1","0"],
            ["1","0","1"]
        ],
        3
    ),
    (
        [
            ["1", "1", "1", "1", "0"],
            ["1", "1", "0", "1", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "0", "0", "0"]
        ],
        1
    ),
    (
        [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"]
        ],
        3
    ),
]

@pytest.mark.parametrize("grid, expected", test_cases)
def test_num_islands_by_dfs(grid, expected):
    assert num_islands_by_dfs(copy.deepcopy(grid)) == expected

@pytest.mark.parametrize("grid, expected", test_cases)
def test_num_islands_by_bfs(grid, expected):
    assert num_islands_by_bfs(copy.deepcopy(grid)) == expected
