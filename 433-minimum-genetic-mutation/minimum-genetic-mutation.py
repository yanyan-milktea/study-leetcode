from collections import deque

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        bank_set = set(bank)
        if endGene not in bank_set:
            return -1
        
        visited = {startGene}
        queue = deque([(startGene, 0)])

        while queue:
            gene, steps = queue.popleft()
            if gene == endGene:
                return steps
            
            for i in range(8):
                for ch in "ACGT":
                    if gene[i] == ch:
                        continue
                    nxt = gene[:i] + ch + gene[i+1:]
                    if nxt not in visited and nxt in bank_set:
                        visited.add(nxt)
                        queue.append((nxt, steps + 1))

        return -1
        