class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # adjacency list
        preMap = defaultdict(list)

        # iterate through each course and prereq
        for course, prereq in prerequisites:
            preMap[course].append(prereq)

        visited = set() # mark as visited

        # run dfs on every course to check if it has been visited before
        def dfs(course):
            # check if course has been visited before
            if course in visited:
                return False
            
            # if course has no prereqs, return True
            if preMap[course] == []:
                return True

            visited.add(course) # mark course as visited now

            # iterate through every prereq for our current mapped course
            for prereq in preMap[course]:
                # if it has not been searched before, return False
                if not dfs(prereq):
                    return False

            visited.remove(course) # unmark course as visited
            preMap[course] = [] # course has no prerequisites

            return True

        # iterate through each course
        for c in range(numCourses):
            if not dfs(c): # if it has not been visited before, return False
                return False

        return True

        # tc: O(n * m), iterare through each course and its prereqs once
        # sc: O(n * m), set contains all n numCourses