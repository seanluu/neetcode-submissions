# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        res = 0

        # return height here
        def dfs(root):
            nonlocal res # use res from diameterOfBinaryTree, not a new local one

            # base case: if root doesn't exist, return 0 
            if not root:
                return 0
            
            # run dfs on each LHS and RHS
            left = dfs(root.left)
            right = dfs(root.right)

            # calculate the best diameter so far
            res = max(res, left + right)
            return 1 + max(left, right) # +1 for the curr node we're at

        dfs(root) # start at root / origin

        return res # return best diameter of binary tree