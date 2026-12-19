class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        def bfs(root):
            pacific_bool = False
            atlantic_bool = False
            if root in pacific: pacific_bool = True
            if root in atlantic: atlantic_bool = True 
            
            seen = set()
            seen.add(root)
            Q = deque()
            Q.append(root)

            while Q:
                r,c = Q.popleft()
                neighbors = [
                    (r-1,c),
                    (r+1,c),
                    (r,c-1),
                    (r,c+1)
                ]
                for nr,nc in neighbors:
                    if nr in range(r_len) and \
                    nc in range (c_len) and \
                    heights[nr][nc] <= heights[r][c] and \
                    (nr,nc) not in seen:
                        Q.append((nr,nc))
                        seen.add((nr,nc))
            if not pacific_bool:
                for s in seen:
                    if s in pacific:
                        pacific_bool = True 
                        break            
            if not atlantic_bool:
                for s in seen:
                    if s in atlantic:
                        atlantic_bool = True 
                        break 
            return pacific_bool, atlantic_bool
        
        # code starts from here
        r_len = len(heights)
        c_len = len(heights[0])

        pacific = set()
        atlantic = set()
        for r in range(r_len):
            pacific.add((r,0))
            atlantic.add((r,c_len-1))

        for c in range(c_len):
            pacific.add((0,c))
            atlantic.add((r_len-1,c))
        final_list = []
        for r in range(r_len):
            for c in range(c_len):
                pacific_bool, atlantic_bool = bfs((r,c))
                if pacific_bool and atlantic_bool:
                    final_list.append((r,c))
        return final_list
