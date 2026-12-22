class Solution:
    def wordBreak(self, s, words):
        words = set(words)
        dp = [False] * (len(s) + 1)
        dp[0] = True
        indices = set([0])
        progressed = True

        while progressed:
            progressed = False
            to_add = set()
            for i in indices:
                for word in words:
                    if i + len(word) > len(s) or i + len(word) in indices:
                        continue
                    # if == -> return True
                    if word in s[i: i + len(word)]:
                        dp[i + len(word)] = True
                        to_add.add(i + len(word))
                        progressed = True
            indices |= to_add 
        return dp[-1]