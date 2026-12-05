from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        
        queue = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:
            word, count = queue.popleft()
            if word == endWord:
                return count
            
            for i in range(len(endWord)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    if word[i] == ch:
                        continue
                    nxt = word[:i] + ch + word[i+1:]
                    if nxt not in visited and nxt in word_set:
                        visited.add(nxt)
                        queue.append((nxt, count + 1))

        return 0
        