class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # adjacency list
        preMap = defaultdict(list)

        # iterate through each course and prereq
        for course, prereq in prerequisites:
            preMap[course].append(prereq)

        visited = set() # courses on the CURRENT dfs path

        # returns True if this course can be finished
        def dfs(course):
            # already on our current path, so we looped back -> cycle
            if course in visited:
                return False
            
            # if course has no prereqs, return True
            if preMap[course] == []:
                return True

            visited.add(course) # add to current path

            # iterate through every prereq for our current mapped course
            for prereq in preMap[course]:
                # if a prereq can't be finished, this course can't either so return False
                if not dfs(prereq):
                    return False

            visited.remove(course) # done checking it, take it off the current path
            preMap[course] = [] # we know it's finishable, clear it so later calls return True right away

            return True

        # iterate through each course
        for c in range(numCourses):
            if not dfs(c): # if any course can't be finished (cycle), return False
                return False

        return True

        # tc: O(V + E), each course's dfs fully runs once (clearing preMap makes repeats instant), each prereq edge is followed once
        # sc: O(V + E), preMap stores every edge, visited + recursion stack hold up to V courses