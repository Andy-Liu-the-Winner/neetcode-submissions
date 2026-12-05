class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {} # (i, current_sum): num of ways to reach target
        def dfs(i, current_sum):
            if i == len(nums):
                return 1 if current_sum == target else 0
            key = (i, current_sum)
            if key not in memo:
                memo[key] = (
                    dfs(i + 1, current_sum + nums[i]) + dfs(i + 1, current_sum - nums[i])
                )
            return memo[key]
        
        return dfs(0, 0)

