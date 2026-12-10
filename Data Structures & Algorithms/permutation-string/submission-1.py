class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # sliding window
        if len(s2) < len(s1):
            return False
        c1 = Counter(s1)
        c2 = Counter(s2[:len(s1)])
        for i in range(len(s1), len(s2)):
            if c1 == c2: return True
            c2[s2[i]] += 1
            if c2.get(s2[i - len(s1)], 0) == 1:
                del c2[s2[i - len(s1)]]
                
            else:
                 c2[s2[i - len(s1)]] -= 1
        print(c1,c2)
        return c1 == c2
        