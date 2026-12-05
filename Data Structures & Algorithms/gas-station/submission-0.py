class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(cost) > sum(gas):
            return -1

        start = 0
        curr = 0

        for i in range(len(gas)):
            g = gas[i]
            c = cost[i]
            
            curr += g - c
            if curr < 0:
                start = i + 1
                curr = 0
        return start

            


            
