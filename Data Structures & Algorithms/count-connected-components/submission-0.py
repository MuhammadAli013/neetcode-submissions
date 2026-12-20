class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        from collections import deque
        def bfs(root):
            SEEN.add(root)
            Q = deque([root])
            while Q:
                node = Q.popleft()
                for neighbor in nodes[node]:
                    if neighbor not in SEEN:
                        SEEN.add(neighbor)
                        Q.append(neighbor)

        nodes = {}
        for i in range(n):
            nodes[i]=set()
        for u,v in edges:
            nodes[u].add(v)
            nodes[v].add(u)

        # bfs for adjacency list
        SEEN = set()
        count = 0
        for j in range(n):
            if j not in SEEN:
                count = count + 1
                bfs(j)
        return count



        