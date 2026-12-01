class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        n = len(arr)
        
        arr = [(arr[i], (arr[i] - x) ** 2, i) for i in range(n)]
        arr.sort(key = lambda x: (x[1], x[2]))
        arr = [arr[i][0] for i in range(k)]
        arr.sort()
        return arr