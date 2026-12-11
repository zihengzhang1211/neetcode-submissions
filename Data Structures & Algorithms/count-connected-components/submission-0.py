class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {}

        for i in range(n):
            adj[i] = []

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()

        def dfs(node):
            if node in visited:
                return
            visited.add(node)

            for neighbor in adj[node]:
                dfs(neighbor)
        
        res = 0

        for i in range(n):
            if not i in visited:
                dfs(i)
                res += 1
        return res





        