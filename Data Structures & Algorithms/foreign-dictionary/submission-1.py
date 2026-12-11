class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {}
        indegree = {}

        for word in words:
            for c in word:
                adj[c] = set()
                indegree[c] = 0

        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i + 1]
            minLen = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            for j in range(minLen):
                if w1[j] != w2[j]:
                    a, b = w1[j], w2[j]

                    if b not in adj[a]:
                        adj[a].add(b)
                        indegree[b] += 1

                    break

        q = deque()
        res = []

        for c in indegree:
            if indegree[c] == 0:
                q.append(c)

        while q:
            node = q.popleft()
            res.append(node)

            for neighbor in adj[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    q.append(neighbor)

        if len(res) != len(adj):
            return ""

        return "".join(res)