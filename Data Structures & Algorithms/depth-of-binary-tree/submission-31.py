# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        # if root element doesn't exist we can just return 0
        if not root:
            return 0

        # return max depth for either the LHS or RHS (+1 to be inclusive)
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))