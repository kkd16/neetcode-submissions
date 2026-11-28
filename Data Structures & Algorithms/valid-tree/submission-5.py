class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # valid tree
        # no cycles
        # fully connected


        # if # of edges != n - 1 , return false

        # build adjacency list
        # edges are undirected so its two edges u -> v and v -> u

        # run dfs on graph

        # return size of visited set == n

        if len(edges) != n - 1:
            return False

        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = set()

        def dfs(u):
            if u in visited:
                return

            visited.add(u)

            for v in adj[u]:
                dfs(v)

        dfs(0)

        return len(visited) == n

        