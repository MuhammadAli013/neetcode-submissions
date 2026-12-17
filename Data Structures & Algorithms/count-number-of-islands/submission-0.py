class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        row_num = len(grid)
        col_num = len(grid[0])

        def bfs(root):
            Q = deque()
            Q.append(root)
            seen.add(root)
            while Q:
                node = Q.popleft()
                r,c = node
                neighbors = [[r-1,c],[r+1,c],[r,c-1],[r,c+1]]
                for _r,_c in neighbors:
                    if _r>=0 and _r < row_num and \
                        _c>=0 and _c< col_num and \
                        grid[_r][_c]=='1' and \
                        (_r,_c) not in seen:
                        Q.append((_r,_c))
                        seen.add((_r,_c))
        COUNT = 0
        for r in range(row_num):
            for c in range(col_num):
                if grid[r][c]=='1' and (r,c) not in seen:
                    COUNT = COUNT + 1
                    bfs((r,c))
        return COUNT
                
