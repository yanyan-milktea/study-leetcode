from collections import deque

class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        n = len(grid)
        queue = deque()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    queue.append((r, c, 0))

        if len(queue) == 0 or len(queue) == n * n:
            return -1
        
        res = 0

        while queue:
            r, c, dist = queue.popleft()
            res = dist
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if (0 <= nr < n and 0 <= nc < n
                    and grid[nr][nc] == 0):
                    grid[nr][nc] = 1
                    queue.append((nr, nc, dist + 1))

        return res
            

        