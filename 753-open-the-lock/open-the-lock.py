from collections import deque

class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        visited = set(deadends)
        if "0000" in visited:
            return -1
        
        queue = deque([("0000", 0)]) # (lock, steps)
        visited.add("0000")

        while queue:
            lock, steps = queue.popleft()
            if lock == target:
                return steps
            
            for i in range(4):
                for move in (1, -1):
                    digit = int(lock[i])
                    new_digit = (digit + move) % 10
                    nxt = lock[:i] + str(new_digit) + lock[i+1:]
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, steps + 1))

        return -1        