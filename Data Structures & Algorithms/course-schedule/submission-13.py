class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # map prereqs to each course
        preMap = defaultdict(list)

        visited = set() # courses on the current dfs path

        for course, prereq in prerequisites:
            preMap[course].append(prereq) # add every prereq to each course's list respectively

        # current course/path that we're exploring
        # returns True if this course can be finished
        def dfs(course):
            if course in visited: # encountered a cycle, return False
                return False

            if preMap[course] == []: # course has no prereqs so we can finish it
                return True

            visited.add(course) # mark as in-progress for checking the prereqs for this current path / course

            # iterate through every prereq for our curr path/course
            for prereq in preMap[course]:
                if not dfs(prereq): # if prereq can't be completed, return False
                    return False

            visited.remove(course) # done with checking the prereqs for curr path.course

            preMap[course] = [] # can be finished, clear it so later calls return True right away

            return True

        # iterate through every course in courses
        for c in range(numCourses):
            if not dfs(c): # if current course cannot be finished, we have a cycle -> return False
                return False

        return True # every course can be finished so we return True 

        # tc: O(V + E), since we explore every vertex once (course), and its edges once (prereqs)
        # sc: O(V + E), preMap stores every edge (prereq), visited + recursion stack hold up to V courses on the current path
