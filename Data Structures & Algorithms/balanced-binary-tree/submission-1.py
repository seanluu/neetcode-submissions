# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # returns [is balanced, height]
        def dfs(root):
            # empty tree: balanced, height 0
            # (has to be a pair since the parent reads [0] and [1])
            if not root:
                return [True, 0]

            # get [balanced, height] for both sides
            left, right = dfs(root.left), dfs(root.right)

            # balanced if both sides are balanced and heights differ by at most 1
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1

            # +1 for the curr node, plus the taller side
            return [balanced, 1 + max(left[1], right[1])]

        # only need the balanced part
        return dfs(root)[0]