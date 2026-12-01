class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zeros, ones, twos = nums.count(0), nums.count(1), nums.count(2)

        i = 0
        j = 0 # start place
        while zeros:
            curr = nums[i]
            if curr == 0:
                nums[i] = nums[j]
                nums[j] = 0
                j += 1
                zeros -= 1
            i += 1
    
        i = 0
        while ones:
            curr = nums[i]
            if curr == 1:
                nums[i] = nums[j]
                nums[j] = 1
                j += 1
                ones -= 1
            i += 1

        i = 0
        while twos:
            curr = nums[i]
            if curr == 2:
                nums[i] = nums[j]
                nums[j] = 2
                j += 1
                twos -= 1
            i += 1
        