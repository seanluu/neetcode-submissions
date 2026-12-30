"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        # graph + deep copy -> dfs to visit every node once, hashmap old -> new
        
        oldToNew = {} # old node -> its copy, also works as our visited set

        # returns the copy of node, making it if it doesn't exist yet
        def dfs(node):
            if node in oldToNew: # already copied, return that copy instead of making another
                return oldToNew[node]

            copy = Node(node.val) # new node, same val, no neighbors yet
            oldToNew[node] = copy # store it before visiting neighbors, so a cycle back here finds it

            # iterate through every neighbor, and add the copy of each neighbor to our copy

            for nei in node.neighbors: # same as checking the 4 directions in a grid
                copy.neighbors.append(dfs(nei)) # dfs gives the neighbor's copy, connect it to our copy
            return copy # hand this copy back to whoever called us

        return dfs(node) if node else None # empty graph -> None, otherwise copy of the starting node

        # tc: O(V + E), each node is copied once, and each edge is looked at twice (undirected, so it's in both neighbor lists)
        # sc: O(V), oldToNew holds V entries and recursion can go V deep, the cloned graph is the output