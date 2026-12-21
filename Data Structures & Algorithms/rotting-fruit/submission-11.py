class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        Q = deque()

        has_one = False
        # has_zero = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    Q.append([r,c])
                # if grid[r][c]==0: # for edge cases
                #     has_zero = True
        #         if grid[r][c] == 1: # for edge cases
        #             has_one = True
        # if len(Q) == 0:
        #     if has_one == False: return 0
        #     else: return -1

        

        def r_c_valid(r,c):
            if r in range(rows) and c in range(cols):
                return True
            else: return False
        time = 0
        while Q:
            for i in range(len(Q)):
                r,c = Q.popleft()
                neighbors = [(r-1,c),(r+1,c),
                            (r,c-1),(r,c+1)]
                for nr,nc in neighbors:
                    if r_c_valid(nr,nc) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        Q.append((nr,nc))

            if Q:
                time = time + 1
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return -1
        return time 

