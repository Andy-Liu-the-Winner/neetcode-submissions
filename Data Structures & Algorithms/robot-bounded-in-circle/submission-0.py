class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        # if it does not changes dir 
        # and not at 0,0 -> False
        x, y = 0, 0
        dir = [(0, 1), (-1, 0), (0, -1), (1, 0)]
        curr_dir = 0 # index i +/- 1 for rotate 
        for e in instructions:
            if e == "G":
                dx, dy = dir[curr_dir]
                x += dx
                y += dy
            elif e == "L":
                curr_dir = (curr_dir + 1) % 4
            elif e == "R":
                curr_dir = (curr_dir - 1) % 4
        return (x == 0 and y == 0) or curr_dir != 0

