class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        # what makes a tree considered valid:
        # - no cycles
        # - fully connected

        # number of edges should never be greater than n - 1 edges
        if len(edges) > n - 1:
            return False

        # adj = [[] for i in range(n)]
        adj = defaultdict(list)
        # iterate through every u (first node) to every v (second node)
        for u, v in edges:
            adj[u].append(v) # connect first node to second node
            adj[v].append(u) # connect second node to first node
            # undirected graph now

        visit = set() # use for in-progress
        
        # current node and parent
        def dfs(node, par):
            # if node has been visited already, mark as False since we have a cycle
            if node in visit:
                return False

            visit.add(node) # mark node as in-progress
            for nei in adj[node]: # iterate through every neighbor of the current node in our adj list
                if nei == par: # if the neighbor node is the same as the parent node, stop
                    continue
                if not dfs(nei, node): # if neighbor can't connect to the current node, invalid tree so return False
                    return False
                
            return True # we have a valid tree

        return dfs(0, -1) and len(visit) == n # start at first level of tree, and check the number of nodes matches

        