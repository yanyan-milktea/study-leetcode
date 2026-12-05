import heapq
from collections import defaultdict

class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
        graph = defaultdict(list)
        for (u, v), p in zip(edges, succProb):
            graph[u].append((v, p))
            graph[v].append((u, p))
        
        visited = set()
        heap = [(-1.0, start_node)]

        while heap:
            neg_prob, node = heapq.heappop(heap)
            if node in visited:
                continue
            if node == end_node:
                return -neg_prob
            visited.add(node)
            for nei, p in graph[node]:
                if nei not in visited:
                    heapq.heappush(heap, (neg_prob * p, nei))
        
        return 0.0

        