class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        def first_occurance(grid):
            rows = len(grid)
            cols = len(grid[0])

            for r in range(rows):
                for c in range(cols):
                    if grid[r][c]==1:
                        root = (r,c)
                        return root

        def neighbors_in_seen(node,seen):
            # print(len(seen))
            # print(seen)
            r,c = node
            neighbors = [
                (r-1,c),(r+1,c),
                (r,c-1),(r,c+1)
            ]
            count = 0
            for nr,nc in neighbors:
                if (nr,nc) in seen:
                    count = count + 1
            return count

        rows = len(grid)
        cols = len(grid[0])

        root = first_occurance(grid)

        Q = deque()
        seen = set()
        Q.append(root)
        seen.add(root)
        processed = set()

        count = 0
        while Q:
            node = Q.popleft()
            processed.add(node)
            r,c = node
            nbr_count  = neighbors_in_seen(node,processed)
            if nbr_count == 0:
                count +=4
            elif nbr_count == 1:
                count += 2
            elif nbr_count == 2:
                count +=0
            elif nbr_count == 3:
                count -= 2
            elif nbr_count == 4:
                count -= 4
            
            # print('r,c',node,'neighbor count', nbr_count)
            # print('seen set',seen,end='\n\n')
            neighbors = [
                (r-1,c),(r+1,c),
                (r,c-1),(r,c+1)
            ]
            for nr,nc in neighbors:
                if nr in range(rows) and \
                nc in range(cols) and \
                grid[nr][nc] == 1 and \
                (nr,nc) not in seen:
                    Q.append((nr,nc))
                    seen.add((nr,nc))
        return count    


### it can be done without any BFS or DFS
# just simple perimeter count
# if neighbor  == water or boundary add 1
# if neighbor == land add 0