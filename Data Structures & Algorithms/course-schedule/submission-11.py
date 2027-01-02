class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        preMap = defaultdict(list) # for every course, we list its prereqs as well

        # iterate through every course and prereq there is
        for course, prereq in prerequisites:
            preMap[course].append(prereq) # for every course, add its prereqs to the preMap

        visited = set() # courses on the current DFS path

        def dfs(course):
            if course in visited: # course is already in our hashset so it is a cycle
                return False # return False since it is a cycle

            if preMap[course] == []: # course has no prereqs
                return True

            visited.add(course) # add to current path

            # iterate through every prereq of this course
            for prereq in preMap[course]:
                if not dfs(prereq): # "can THIS prereq be finished?"
                    return False # if not, the course we're on can't be finished

            visited.remove(course) # done checking the course, so we take it off the curr path
            preMap[course] = [] # can be finished, we clear it so later calls return True right away

            return True

        # iterate through each course
        for c in range(numCourses):
            if not dfs(c): # if current course can't be finished aka has a cycle, we return False
                return False

        return True # every course can be finished, no cycle anywhere