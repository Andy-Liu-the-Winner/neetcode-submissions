class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # trie + dfs
        # build trie 
        root = TrieNode()
        for word in words:
            ptr = root
            for ch in word: 
                # add node if not present
                if ch not in ptr.children:
                    ptr.children[ch] = TrieNode()
                ptr = ptr.children[ch]
            ptr.word = word # marks end cap

        # dfs (takes in node for matching)
        m, n = len(board), len(board[0])
        res = []
        dir = [(1, 0), (-1, 0), (0, -1), (0, 1)]
        def dfs(i, j, node):
            if not (0<= i < m and 0<= j < n):
                return 
            e = board[i][j]
            if e not in node.children:
                return 

            node = node.children[e]
            if node.word:
                res.append(node.word)
                node.word = None # delete after used
            board[i][j] = "polluted"  
            for di, dj in dir:
                dfs(i + di,j + dj, node)    
            board[i][j] = e
        for i in range(m):
            for j in range(n):
                dfs(i, j, root)
        return res
            
