class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # a step to cycle entrance
        # t step for meet
        # how is a calculated: t - (t - a), where t is the cycle len
        # so there is "a" step remain for the remaining cycle to return entrance
        
        slow = fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow 