class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {}
        for i in range(numCourses):
            adj[i] = []

        indegree = [0]*numCourses
        for j,i in prerequisites:
            adj[i].append(j)
            indegree[j] +=1

        from collections import deque
        Q = deque()

        serial = []

        for i in range(len(indegree)):
            if indegree[i]==0:
                Q.append(i)
                serial.append(i)
        completed_courses = 0
        while Q:
            node = Q.popleft()
            completed_courses +=1
            neighbors = adj[node]
            for nbr in neighbors:
                indegree[nbr]-=1
                if indegree[nbr]==0:
                    Q.append(nbr)
                    serial.append(nbr)
        
        if completed_courses == numCourses:
            return serial
        else:
            return []