class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        seen = set() # global seen
        m, n = len(grid), len(grid[0])
        dir = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        def dfs(i, j) -> None: # return None!
            if not (0 <= i < m and 0 <= j < n):
                return 
            if (i, j) in seen or grid[i][j] == '0':
                return 
            seen.add((i, j))
            for di, dj in dir:
                new_i, new_j = di + i, dj + j
                dfs(new_i, new_j)
                    
        
        for i in range(m):
            for j in range(n):
                e = grid[i][j]
                if (i, j) in seen:
                    continue
                if e == '1':

                    count += 1
                    dfs(i, j)
        return count