class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adjList = [[] for crs in range(numCourses)]
        for u, v in prerequisites:
            adjList[u].append(v)

        done = set() # when a course has been fully explored from course start node and successfully reached the end of the dependencies with no cyclees, memo exit

        visiting = set() # THE CURRENT ACTIVE DFS PATH

        def dfs(course):
            if course in visiting:
                return False
            if course in done:
                return True

            visiting.add(course)
            for nei in adjList[course]:
                if not dfs(nei): # propogate upwards
                    return False
            visiting.remove(course)
            done.add(course)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False
        return True