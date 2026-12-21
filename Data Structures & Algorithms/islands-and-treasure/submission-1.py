class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        rows = len(grid)
        cols = len(grid[0])
        dist = 0
        Q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==0:
                    Q.append((r,c))
        # print(Q)

        while Q:
            for i in range(len(Q)):
                r,c = Q.popleft()
                neighbors = [
                    (r-1,c), (r+1,c), (r,c-1),(r,c+1)
                ]
                for (nr,nc) in neighbors:
                    if nr in range(rows) and nc in range(cols) and\
                    grid[nr][nc]==INF:
                        grid[nr][nc]=dist + 1
                        Q.append((nr,nc))
            if Q:
                dist = dist + 1
