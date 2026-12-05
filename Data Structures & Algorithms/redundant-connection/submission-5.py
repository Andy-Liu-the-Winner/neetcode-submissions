class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # union find
        parent = [i for i in range(len(edges) + 1)]

        def find(node):
            while node != parent[node]:
                node = parent[node]
            return node

        for a, b in edges:
            a_lead, b_lead = find(a), find(b)
            if a_lead == b_lead:
                return [a, b]

            parent[a_lead] = b_lead