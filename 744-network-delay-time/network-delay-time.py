from collections import defaultdict
import heapq

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))
        
        heap = [(0, k)] # (time, node)
        dist = {} # node : time

        while heap:
            time, node = heapq.heappop(heap)
            if node in dist:
                continue
            dist[node] = time
            for v, w in graph[node]:
                if v not in dist:
                    heapq.heappush(heap, (time + w, v))

        return max(dist.values()) if n == len(dist) else -1
        