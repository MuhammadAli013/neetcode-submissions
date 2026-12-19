class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        def bfs(roots):
            Q = deque(list(roots))
            seen = set(roots)

            while Q:
                (r,c) = Q.popleft()
                neighbors = [
                    (r-1,c),
                    (r+1,c),
                    (r,c-1),
                    (r,c+1)
                ]

                for nr,nc in neighbors:
                    if nr in range(r_len) and \
                    nc in range(c_len) and \
                    (nr,nc) not in seen and \
                    heights[nr][nc]>=heights[r][c]:
                        Q.append((nr,nc))
                        seen.add((nr,nc))
            return seen

        r_len = len(heights)
        c_len = len(heights[0])

        pacific_seen_set = set()
        atlantic_seen_set = set()

        for r in range(r_len):
            pacific_seen_set.add((r,0))
            atlantic_seen_set.add((r,c_len-1))

        for c in range(c_len):
            pacific_seen_set.add((0,c))
            atlantic_seen_set.add((r_len-1,c))

        atlantic_flow_set = bfs(atlantic_seen_set)
        pacific_flow_set = bfs(pacific_seen_set)
        both_flow_list = list(atlantic_flow_set.intersection(pacific_flow_set))
        return both_flow_list