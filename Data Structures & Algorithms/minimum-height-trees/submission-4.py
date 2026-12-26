class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        # get adjacency dictionary 
        if n==1: return [0]
        adj = {}
        for i in range(n):
            adj[i] = set()
        for u,v in edges:
            adj[u].add(v)
            adj[v].add(u)
        # print(adj)

        Q = deque()
        for key in adj:
            if len(adj[key]) == 1:
                Q.append(key)
        # print(Q)
        remaining = n
        while remaining > 2:
            layer_size = len(Q)
            remaining = remaining - layer_size
            for i in range(len(Q)):
                node = Q.popleft()
                nbr = next(iter(adj[node])) # single value
                # adj[node] is actually a set with 1 value
                del adj[node]
                adj[nbr].remove(node)

                if len(adj[nbr]) == 1:
                    Q.append(nbr)
        return list(Q)

