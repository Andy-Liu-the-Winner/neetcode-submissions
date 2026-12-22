class Solution:
    def wordBreak(self, s, words):
        words = set(words)
        dp = [False] * (len(s) + 1)
        dp[0] = True
        indices = set([0])
        frontier = {0}                     # NEW: positions found last round

        while frontier:                    # CHANGED: stop when nothing new was found
            to_add = set()
            for i in frontier:             # CHANGED: only check the new ones
                for word in words:
                    if i + len(word) > len(s) or i + len(word) in indices:
                        continue
                    if s[i: i + len(word)] == word:
                        dp[i + len(word)] = True
                        to_add.add(i + len(word))
            indices |= to_add
            frontier = to_add              # NEW: next round checks only these
        return dp[-1]
