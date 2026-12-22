class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}
        indegree = [0]*numCourses
        for i in range(numCourses):
            adj[i] = []
        for j,i in prerequisites:
            adj[i].append(j)
            indegree[j]+=1
        
        Q = deque()
        for i in range(len(indegree)):
            if indegree[i] == 0:
                Q.append(i)
        
        completed_course = 0
        while Q:
            n = Q.popleft()
            completed_course +=1
            neighbors = adj[n]
            for nbr in neighbors:
                indegree[nbr]-=1
                if indegree[nbr] == 0:
                    Q.append(nbr)
        
        return numCourses == completed_course
