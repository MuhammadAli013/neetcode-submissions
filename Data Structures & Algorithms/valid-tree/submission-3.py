class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n!=len(edges)+ 1:
            return False
        adj = {}
        for i in range(n):
            adj[i]=[]

        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)

        # connected or not
        root = list(adj.keys())[0]

        Q = deque()
        seen = set()

        Q.append(root)
        seen.add(root)

        while Q:
            node = Q.popleft()
            neighbors = adj[node]
            for nbr in neighbors:
                if nbr not in seen:
                    Q.append(nbr)
                    seen.add(nbr)
        if len(seen) == n:
                return True
        return False