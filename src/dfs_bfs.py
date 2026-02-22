# 200. Number of Islands
# https://leetcode.com/problems/number-of-islands/description/

from collections import deque

def num_islands_by_dfs(grid: list[list[str]]) -> int:
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
            return
        grid[r][c] = "0"
        dfs(r+1, c)
        dfs(r-1, c)
        dfs(r, c+1)
        dfs(r, c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)
    return count


def num_islands_by_bfs(grid):
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0
    queue = deque()

    def bfs(r, c):
        queue.append((r, c))
        while queue:
            x, y = queue.popleft()
            if x < 0 or y < 0 or x >= rows or y >= cols or grid[x][y] == '0':
                continue
            grid[x][y] = '0'  # Mark as visited
            queue.append((x+1, y))
            queue.append((x-1, y))
            queue.append((x, y+1))
            queue.append((x, y-1))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                bfs(r, c)

    return count
