class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # # BFS
        # n = len(edges)
        # adj = {}
        # for i in range(1,n+1):
        #     adj[i] = []
        
        # def bfs(start,end):
        #     Q = deque([start])
        #     seen = set([start])
        #     while Q:
        #         node = Q.popleft()
        #         if node == end:
        #             return True
        #         else:
        #             neighbors = adj[node]
        #             for nbr in neighbors:
        #                 if nbr not in seen:
        #                     seen.add(nbr)
        #                     Q.append(nbr)
        #     return False


        # for start,end in edges:
        #     if bfs(start,end):
        #         return [start,end]
        #     else:
        #         adj[start].append(end)
        #         adj[end].append(start)
                
        # # print(adj)
        n = len(edges)
        parent = list(range(n+1))
        def find(node):
            while parent[node] != node:
                node = parent[node]
            return node
        def union(root_st,root_end):
            parent[root_end] = find(root_st)
        for start,end in edges:
            root_st = find(start)
            root_end = find(end)
            if root_st == root_end:
                return [start,end]
            else:
                union(root_st,root_end)
        return [99,99]
        
    