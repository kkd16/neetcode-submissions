class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # build graph of course, prereqs
        # adjacency list
        # {courses = [pre-reqs]}
        # scan entire graph (dfs)
        # if any cycles, return false
        # if no cycles, return true

        adj = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            adj[b].append(a)

        print(adj)

        visited = set()
        def dfs(curr):
            if curr in visited:
                return False

            visited.add(curr)
            for c in adj[curr]:
                if not dfs(c):
                    return False
            visited.remove(curr)

            adj[curr] = []
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False

        return True


            

        