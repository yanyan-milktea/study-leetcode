class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        INF = float('inf')
        prices = [INF] * n
        prices[src] = 0

        for _ in range(k + 1):           # at most k+1 edges
            tmp = prices[:]              # ⚠️ key：copy，don't change
            for u, v, w in flights:
                if tmp[u] < INF:
                    prices[v] = min(prices[v], tmp[u] + w)

        return prices[dst] if prices[dst] < INF else -1