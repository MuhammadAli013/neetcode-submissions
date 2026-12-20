"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None: return None
        start_value = node.val
        def bfs_to_get_adj_map(start):
            adj_map = {}
            seen = set()
            seen.add(start)
            Q = deque()
            Q.append(start)

            while Q:
                node = Q.popleft()
                adj_map[node.val] = set()
                for nbr in node.neighbors:
                    adj_map[node.val].add(nbr.val)
                    if nbr not in seen:
                        seen.add(nbr)
                        Q.append(nbr)
            return adj_map

        adj_map = bfs_to_get_adj_map(node)
        # print(adj_map)
        # now reverse

        NODES_dictionary = {}
        for node in adj_map:
            NODES_dictionary[node] = Node(node)

        for node in adj_map:
            main_node = NODES_dictionary[node]
            neighbor_nodes = []
            for nbr in adj_map[node]:
                neighbor_nodes.append(NODES_dictionary[nbr])
            main_node.neighbors = neighbor_nodes
        return NODES_dictionary[start_value]

        