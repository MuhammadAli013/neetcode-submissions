class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # need the adj dict
        adj = {}
        for i in range(1,n+1):
            adj[i] = set()
        for i,j in trust:
            adj[j].add(i)

        # getting the logest key
        long_key = max(adj, key= lambda k: len(adj[k]), default = None)
        if long_key is None: return -1
        
        # check if everyone belives him
        everyone_believe = False
        if len(adj[long_key])==n-1:
            eveeryone_belive = True
        else:
            return -1
        
        for key in adj:
            if key == long_key:
                continue
            if long_key in adj[key]:
                return -1
        return long_key


        
