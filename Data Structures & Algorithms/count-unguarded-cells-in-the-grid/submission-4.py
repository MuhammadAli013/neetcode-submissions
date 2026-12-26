class Solution:
    def countUnguarded(self, m: int, n: int, guards: List[List[int]], walls: List[List[int]]) -> int:
    #     # brute force?
    #     len_walls = len(walls)
    #     len_guards = len(guards)
    #     total_len = m*n

    #     wallset = set()
    #     for r,c in walls:
    #         wallset.add((r,c))
    #     for r,c in guards:
    #         wallset.add((r,c))

    #     guarded = set()

    #     for r in range(m):
    #         wallset.add((r,-1))
    #         wallset.add((r,n))
    #     for c in range(n):
    #         wallset.add((-1,c))
    #         wallset.add((m,c))

    #     for r,c in guards:
    #         rr = r
    #         rc=c+1
    #         while (rr,rc) not in wallset:
    #             # print(rr,rc)
    #             guarded.add((rr,rc))
    #             rc = rc+1
    #         lr = r
    #         lc = c-1
    #         while (lr,lc) not in wallset:
    #             # print(lr,lc)
    #             guarded.add((lr,lc))
    #             lc = lc-1
    #         ur = r-1
    #         uc = c
    #         while (ur,uc) not in wallset:
    #             # print(ur,uc)
    #             guarded.add((ur,uc))
    #             ur = ur - 1    
    #         dr = r+1
    #         dc = c
    #         while (dr,dc) not in wallset:
    #             # print(dr,dc)
    #             guarded.add((dr,dc))
    #             dr = dr + 1
    #         len_guarded = len(guarded)

    #     ans = total_len - len_walls - len_guards - len_guarded

    #     return ans
    # # wallset


        EMPTY = 0
        BLOCKED = 1      # wall or guard
        GUARDED = 2

        grid = [[EMPTY] * n for _ in range(m)]

        for r, c in walls:
            grid[r][c] = BLOCKED
        for r, c in guards:
            grid[r][c] = BLOCKED

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for r, c in guards:
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                while 0 <= nr < m and 0 <= nc < n and grid[nr][nc] != BLOCKED:
                    grid[nr][nc] = GUARDED
                    nr += dr
                    nc += dc

        unguarded = 0
        for row in grid:
            unguarded += row.count(EMPTY)

        return unguarded