from collections import deque

class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])

        if k >= m + n - 2:
            return m + n - 2

        queue = deque([(0, 0, k, 0)])
        visited = {(0, 0, k)}

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            r, c, remain, steps = queue.popleft()
            if r == m - 1 and c == n - 1:
                return steps
            
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if (0 <= nr < m and 0 <= nc < n):
                    nk = remain - grid[nr][nc]
                    if (nk >= 0 and (nr, nc, nk) not in visited):
                        visited.add((nr, nc, nk))
                        queue.append((nr, nc, nk, steps + 1))

        return -1

        