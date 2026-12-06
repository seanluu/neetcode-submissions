# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        # root element doesn't exist so we return nothing
        if not root:
            return None

        # otherwise we just swap our lefts and rights to invert
        root.left, root.right = root.right, root.left
        
        # run dfs on LHS
        self.invertTree(root.left)

        # run dfs on RHS
        self.invertTree(root.right)

        return root