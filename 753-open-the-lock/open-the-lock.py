from collections import deque

class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        visited = set(deadends)
        if "0000" in visited:
            return -1

        queue = deque([("0000", 0)]) # (digits, steps)

        visited.add("0000")

        while queue:
            state, steps = queue.popleft()
            if state == target:
                return steps
            
            for i in range(4):
                digit = int(state[i])
                for move in (1, -1):
                    new_digit = (digit + move) % 10
                    nxt = state[:i] + str(new_digit) + state[i + 1:]
                    if nxt not in visited:
                        visited.add((nxt))
                        queue.append((nxt, steps + 1))

        return -1
        