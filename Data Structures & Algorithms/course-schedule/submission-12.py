class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        preMap = defaultdict(list)

        visited = set()

        for course, prereq in prerequisites:
            preMap[course].append(prereq)

        def dfs(course):
            if course in visited:
                return False

            if preMap[course] == []:
                return True

            visited.add(course)

            for prereq in preMap[course]:
                if not dfs(prereq):
                    return False

            visited.remove(course)

            preMap[course] = []

            return True

        for c in range(numCourses):
            if not dfs(c):
                return False

        return True

