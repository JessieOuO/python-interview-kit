from dfs_bfs import num_islands

def test_num_islands():
    grid = [
        ["1","1","0"],
        ["0","1","0"],
        ["1","0","1"]
    ]
    assert num_islands(grid) == 3
