from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        i = 0
        c = Counter(hand)
        d = dict(sorted(c.items()))

        for e in d:
            while d[e] > 0:
                d[e] -= 1
                for i in range(e + 1, e + groupSize):
                    if i not in d or d[i] == 0:
                        return False
                    d[i] -= 1
        return True