from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1':
                    count += dfs(grid, rows, cols, i, j)
        return count


def dfs(grid, rows, cols, i, j):
    queue = deque([(i,j)])
    grid[i][j] = '0'

    while len(queue) > 0:
        r,c = queue.popleft()
        for dr, dc in [(0,1),(1,0),(0,-1),(-1,0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                grid[nr][nc] = '0'
                queue.append((nr,nc))
            
    return 1
            
            
            
        