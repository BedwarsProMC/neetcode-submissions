class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # Time: O()
        # Space: O()
        
        adjList = defaultdict(list)
        for u, v in prerequisites:
            adjList[u].append(v)
        print(adjList)

        valid = set() # all courses that when starting at, can get to end fine

        def dfs(course, path): # explores all dependencies from this node outwards, returns True if no repeated nodes found on the path, returns False if a repeated node therefore a cycle, therefore impossible dependency

            if course in valid: # MEMOISATION THE RESULT for optimal perf
                return True

            for node in adjList[course]:
                # BASE CASE: cycle detected
                if node in path:
                    return False
                path.add(node)

                # RECURSIVE CASE
                if not dfs(node, path):
                    return False # bubble up the recursive call stack

                path.remove(node)

            # cache if valid after exploring all dependencies
            valid.add(course)
            return True # SUCCESSSDSD USUDN ASUDN AUSNDUASND


        for course in range(numCourses):
            if not dfs(course, {course}):
                return False # CYCLE DETECTED

        # resolved all dependencies successfully - not a single False
        return True

