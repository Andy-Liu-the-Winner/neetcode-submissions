class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        
        def index_to_matrix(index):
            # index [array] -> (i, j) [matrix]
            i = index // n
            j = index % n
            return (i, j)
        
        # binary search
        lo, hi = 0, m * n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            i, j = index_to_matrix(mid)
            e = matrix[i][j]
            print(e)
            if e == target:
                return True
            elif target > e:
                lo = mid + 1
            else:
                hi = mid - 1

        return False 
        