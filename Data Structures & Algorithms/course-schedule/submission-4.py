class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}
        for c, p in prerequisites:
            if p not in adj:
                adj[p] = []
            if c not in adj:
                adj[c] = []
            adj[p].append(c)
        
        def dfs(node, visit):
            if node in visit:
                return False
            visit.add(node)
            for nei in adj[node]:
                if not dfs(nei, visit):
                    return False
            visit.remove(node)
            adj[node] = []
            return True
        
        for c in adj.keys():
            if not dfs(c, set()):
                return False
        return True
        