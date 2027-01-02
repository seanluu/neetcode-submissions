class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        # what makes a tree considered valid:
        # - no cycles
        # - fully connected

        # number of edges should never be greater than n - 1 edges
        # a tree with n nodes has exactly n - 1 edges, more than that means there has to be a cycle
        if len(edges) > n - 1:
            return False

        # adj = [[] for i in range(n)]
        adj = defaultdict(list)
        # each edge connects u and v
        for u, v in edges:
            adj[u].append(v) # connect first node to second node
            adj[v].append(u) # connect second node to first node
            # undirected graph now

        visit = set() # every node we've reached (used for cycle check AND connected check)
        
        # current node and parent
        # parent = the node we came from
        def dfs(node, par):
            # if node has been visited already, mark as False since we have a cycle
            if node in visit:
                return False

            visit.add(node) # mark as visited (we never remove it)
            for nei in adj[node]: # iterate through every neighbor of the current node in our adj list
                if nei == par: # the edge we came in on, skip it (not a cycle)
                    continue
                if not dfs(nei, node): # a cycle was found down that path -> not a tree
                    return False
                
            return True # no cycle found from this node

        # start at node 0 with no parent (-1), then check we reached all n nodes
        return dfs(0, -1) and len(visit) == n

        # tc: O(V + E), each node is visited once (V), and each edge is checked twice, once from each side since undirected (E)
        # sc: O(V + E), adj stores every edge twice (E), visit + recursion stack hold up to V nodes (V)
        