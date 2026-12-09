class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = [[] for i in range(numCourses)]
        for crs, pre in prerequisites:
            adjList[crs].append(pre)

        output = []

        done = set()
        visiting = set()

        def dfs(course):
            if course in done:
                return True
            if course in visiting:
                return False

            visiting.add(course)
            for nei in adjList[course]:
                if not dfs(nei):
                    return False
            visiting.remove(course)
            done.add(course)
            output.append(course)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []
        return output