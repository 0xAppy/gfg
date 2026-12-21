class Solution:
    def wordLadder(self, words, s, e):
        
        # Edge Case
        if e not in words:
            return 0
        
        wordSet = set(words)
        
        queue = deque()
        lvl = 1
        
        queue.append((s, lvl))
        
        while len(queue) != 0:
            start, lvl = queue.popleft()
            
            if start == e:
                return lvl
            
            for i in range(len(start)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c == start[i]:
                        continue
                    new = start[:i] + c + start[i+1:]
                    if new in wordSet:
                        queue.append((new, lvl + 1))
                        wordSet.remove(new)
        
        return 0
 
        
        
        