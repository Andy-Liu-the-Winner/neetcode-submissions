class Solution:
    def calcEquation(self, equations, values, queries):
        graph = defaultdict(list)

        # Build weighted graph
        for (a, b), v in zip(equations, values):
            graph[a].append((b, v))
            graph[b].append((a, 1 / v))

        def dfs(node, target, product, visited):
            if node == target:
                return product

            visited.add(node)

            for nei, weight in graph[node]:
                if nei in visited:
                    continue

                res = dfs(nei, target, product * weight, visited)
                if res != -1:
                    return res

            return -1.0

        ans = []
        for a, b in queries:
            if a not in graph or b not in graph:
                ans.append(-1.0)
            else:
                ans.append(dfs(a, b, 1.0, set()))

        return ans