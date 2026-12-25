class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        def get_neighbors(string):
            def modify_val(n):
                if n==10: return 0
                elif n==-1: return 9
                return n 
            neighbors =[]
            for i in range(4):
                char = string[i]
                up = int(char)+1
                down = int(char) - 1
                up = modify_val(up)
                down = modify_val(down)
                neighbors.append(string[:i]+str(up)+string[i+1:])
                neighbors.append(string[:i]+str(down)+string[i+1:])
            return neighbors
        deadends = set(deadends)
        if '0000' in deadends: return -1
        root = '0000'
        Q = deque(['0000'])
        seen = set(['0000'])

        steps = 0
        while Q:
            for i in range(len(Q)):
                node = Q.popleft()
                if node == target:
                    return steps
                neighbors = get_neighbors(node)
                for nbr in neighbors:
                    if nbr not in seen and nbr not in deadends:
                        Q.append(nbr)
                        seen.add(nbr)
            steps = steps + 1
        return -1