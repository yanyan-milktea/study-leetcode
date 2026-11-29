from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)

        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
            return -1
        
        queue = deque([(0, 0, 1)]) # (row, col, cells)
        visited = {(0, 0)} # (row, col)

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1),
                      (1, 1), (1, -1), (-1, 1), (-1, -1)]

        while queue:
            row, col, cells = queue.popleft()
            if row == n - 1 and col == n - 1:
                return cells
            
            for dr, dc in directions:
                nr = row + dr
                nc = col + dc
                if (0 <= nr < n and 0 <= nc < n
                    and (nr, nc) not in visited
                    and grid[nr][nc] == 0):
                    visited.add((nr, nc))
                    queue.append((nr, nc, cells + 1))

        return -1