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
            # res lives in diameterOfBinaryTree, not in dfs, and it's not global either
            # we need nonlocal because we reassign res below (res = max(...)),
            # and in python, assigning to a name inside a function makes it a new local
            # variable by default, so without nonlocal, res would be a new empty local
            # and reading it in max(res, ...) would crash with UnboundLocalError
            # (we wouldn't need this if res were a list we only .append() to)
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