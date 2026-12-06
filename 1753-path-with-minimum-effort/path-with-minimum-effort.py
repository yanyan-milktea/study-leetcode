import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        m = len(heights)
        n = len(heights[0])
        heap = [(0, 0, 0)] # effort, r, c
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        visited = set()

        while heap:
            effort, r, c = heapq.heappop(heap)
            if (r, c) in visited:
                continue
            if r == m - 1 and c == n - 1:
                return effort
            visited.add((r, c))

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited:
                    new_effort = max(effort, abs(heights[nr][nc] - heights[r][c]))
                    heapq.heappush(heap, (new_effort, nr, nc))
        
        return 0
        