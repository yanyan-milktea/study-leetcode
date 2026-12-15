import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, nei, t in times:
            graph[u].append((nei, t))
        
        heap = [(0, k)] # (time, node)
        dist = {} # (node : time)

        while heap:
            time, node = heapq.heappop(heap)
            if node in dist:
                continue
            dist[node] = time
            for nei, t in graph[node]:
                heapq.heappush(heap, (time + t, nei))

        return max(dist.values()) if len(dist) == n else -1



        