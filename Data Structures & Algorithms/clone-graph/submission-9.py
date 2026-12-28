"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        # graph + need to visit every node once to copy it -> DFS (BFS works too)
        # DFS fits nicely since dfs(nei) returns the neighbor's copy, so we can link it right away
        
        oldToNew = {} # hashmap to map old to new nodes

        # run dfs on our current node
        def dfs(node):
            # if node has already been seen before, then just return its original mapped version
            if node in oldToNew:
                return oldToNew[node]

            # otherwise, we create a copy of the current node (same val, no neighbors yet)
            copy = Node(node.val)
            oldToNew[node] = copy # store copy b4 visiting neighbors, so a neighbor that points back to this node finds it

            # iterate through every neighbor of the node
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei)) # dfs gives the neighbor's copy, connect it to our copy
            return copy

        # empty graph returns None, otherwise we ret the copy of the starting node (dfs(node))
        return dfs(node) if node else None

