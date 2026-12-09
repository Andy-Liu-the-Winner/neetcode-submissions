class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) == 0: return 0
        s = 0
        l = 0
        h = 0
        substract = 0

        for r in range(len(height)):
            if h <= height[r]:
                s += h * (r - l - 1) - substract
                # reset
                l = r
                substract = 0
                h = height[r]
            else:
                substract += height[r]

        # cover the ass part
        right_wall = 0
        for r in range(len(height) - 1, l, -1):
            right_wall = max(right_wall, height[r])
            s += right_wall - height[r]

        return s