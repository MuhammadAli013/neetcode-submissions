class Solution:
    def solve(self, board: List[List[str]]) -> None:
        def bfs(root):
            if board[root[0]][root[1]] == "X": return 
            if root in seen: return
            seen.add(root)
            Q = deque()
            Q.append(root)
            while Q:
                r,c = Q.popleft()
                neighbors = [(r-1,c),(r+1,c),(r,c-1),(r,c+1)]
                for _r,_c in neighbors:
                    if _r in range(r_len) and \
                    _c in range(c_len) and \
                    (_r,_c) not in seen and \
                    board[_r][_c] == 'O':
                        Q.append((_r,_c))
                        seen.add((_r,_c))
        def boundary(r,c,r_len,c_len):
            if r==0 or r == r_len -1 or c == 0 or c == c_len - 1:
                return True
            else: return False 
        seen = set()
        r_len = len(board)
        c_len = len(board[0])

        for r in range(r_len):
            for c in range(c_len):
                if boundary(r,c,r_len,c_len):
                    node = (r,c)
                    bfs(node)
        
        for r in range(r_len):
            for c in range(c_len):
                if (r,c) not in seen:
                    board[r][c]='X'
