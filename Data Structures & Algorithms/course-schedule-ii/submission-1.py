class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        # must take course b before we can take course a 
        # for [0, 1], we must have taken 1 before we can take 0 essentially

        # "return a valid ordering" with before/after rules -> topological sort, empty list if there's a cycle

        order = [] # output is a list

        preMap = defaultdict(list)

        # iterate through each course and prereq
        for course, prereq in prerequisites:
            preMap[course].append(prereq) # add each prereq to each respective course's list

        visited = set() # courses on the current DFS path

        done = set() # courses fully finished and already in the order

        def dfs(course):
            if course in visited: # on current path -> cycle
                return False

            if course in done: # course has already been added to the order
                return True

            visited.add(course) # mark as a course in-progress where we're exploring its prereqs

            # iterate through each course's respective prereqs
            for prereq in preMap[course]:
                if not dfs(prereq): # prereq can't be completed, return False
                    return False

            visited.remove(course) # course prereq exploration is no longer in-progress

            order.append(course) # all its prereqs are already in order (they finished first), so this course goes after them
            done.add(course) # mark that course as done so we don't repeat it again for future iterations

            return True

        # iterate through each course once
        for c in range(numCourses):
            if not dfs(c):
                return [] # return an empty array because we could not finish all courses

        return order # return final list of order of courses we can take to finish all courses

        # tc: O(V + E), iterate through each vertex (course) once, and each edge (prereq) once
        # sc: O(V + E), preMap accounts for every edge (prereq), and visited accounts for every vertex (course)
        # and done accounts for every vertex (course) and if it has been added to the order array yet