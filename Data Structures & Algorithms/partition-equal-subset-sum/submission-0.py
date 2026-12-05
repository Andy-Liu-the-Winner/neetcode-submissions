class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums) // 2
        if s * 2 != sum(nums): return False
        memo = {}

        def dfs(i, remaining):
            if remaining == 0:
                return True
            if i == len(nums) or remaining < 0:
                return False
            
            key = (i, remaining)
            if key in memo:
                return memo[key]
            
            memo[key] = dfs(i + 1, remaining) or dfs(i + 1, remaining - nums[i]) # take or not take
            return memo[key]
        return dfs(0, s)
